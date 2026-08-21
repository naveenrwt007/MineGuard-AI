import cv2
import numpy as np


def resize_keep_aspect(image, width=1200):

    h, w = image.shape[:2]

    scale = width / w

    new_height = int(
        h * scale
    )

    return cv2.resize(
        image,
        (width, new_height)
    )


def classify_surface_change(score):

    if score < 0.05:
        return "STABLE"

    elif score < 0.10:
        return "LOW CHANGE"

    elif score < 0.20:
        return "MODERATE CHANGE"

    elif score < 0.35:
        return "HIGH CHANGE"

    else:
        return "SEVERE CHANGE"


def calculate_surface_change(
    before_path,
    after_path,
    registration_width=1200
):

    before = cv2.imread(
        str(before_path)
    )

    after = cv2.imread(
        str(after_path)
    )

    if before is None:
        raise FileNotFoundError(
            f"Could not load BEFORE image: {before_path}"
        )

    if after is None:
        raise FileNotFoundError(
            f"Could not load AFTER image: {after_path}"
        )


    # --------------------------------
    # Resize
    # --------------------------------

    before = resize_keep_aspect(
        before,
        registration_width
    )

    after = resize_keep_aspect(
        after,
        registration_width
    )


    before_gray = cv2.cvtColor(
        before,
        cv2.COLOR_BGR2GRAY
    )

    after_gray = cv2.cvtColor(
        after,
        cv2.COLOR_BGR2GRAY
    )


    # --------------------------------
    # SIFT feature detection
    # --------------------------------

    sift = cv2.SIFT_create(
        nfeatures=6000
    )

    kp_before, desc_before = (
        sift.detectAndCompute(
            before_gray,
            None
        )
    )

    kp_after, desc_after = (
        sift.detectAndCompute(
            after_gray,
            None
        )
    )

    if (
        desc_before is None
        or desc_after is None
    ):
        raise ValueError(
            "Could not extract enough image features."
        )


    # --------------------------------
    # Feature matching
    # --------------------------------

    matcher = cv2.BFMatcher(
        cv2.NORM_L2
    )

    matches = matcher.knnMatch(
        desc_after,
        desc_before,
        k=2
    )

    good_matches = []

    for m, n in matches:

        if m.distance < (
            0.70 * n.distance
        ):
            good_matches.append(m)


    if len(good_matches) < 10:

        raise ValueError(
            "Insufficient reliable matches "
            "for surface-change analysis."
        )


    # --------------------------------
    # Homography
    # --------------------------------

    src_points = np.float32([
        kp_after[
            match.queryIdx
        ].pt

        for match in good_matches
    ]).reshape(
        -1,
        1,
        2
    )


    dst_points = np.float32([
        kp_before[
            match.trainIdx
        ].pt

        for match in good_matches
    ]).reshape(
        -1,
        1,
        2
    )


    homography, inlier_mask = (
        cv2.findHomography(
            src_points,
            dst_points,
            cv2.RANSAC,
            5.0
        )
    )


    if homography is None:

        raise ValueError(
            "Image registration failed."
        )


    inliers = int(
        inlier_mask.sum()
    )

    inlier_ratio = (
        inliers
        / len(good_matches)
    )


    # --------------------------------
    # Warp AFTER image
    # --------------------------------

    height, width = (
        before.shape[:2]
    )

    aligned_after = (
        cv2.warpPerspective(
            after,
            homography,
            (width, height)
        )
    )


    # --------------------------------
    # Valid overlap mask
    # --------------------------------

    after_mask = np.ones(
        after_gray.shape,
        dtype=np.uint8
    ) * 255

    aligned_mask = (
        cv2.warpPerspective(
            after_mask,
            homography,
            (width, height)
        )
    )

    valid_mask = (
        aligned_mask > 0
    )


    # --------------------------------
    # Safe ROI
    # --------------------------------

    margin_x = int(
        width * 0.10
    )

    margin_y = int(
        height * 0.10
    )

    roi_mask = np.zeros_like(
        valid_mask,
        dtype=bool
    )

    roi_mask[
        margin_y:height-margin_y,
        margin_x:width-margin_x
    ] = True

    analysis_mask = (
        valid_mask
        & roi_mask
    )


    # Erode uncertain borders
    mask_uint8 = (
        analysis_mask.astype(
            np.uint8
        ) * 255
    )

    kernel = np.ones(
        (15, 15),
        np.uint8
    )

    mask_eroded = cv2.erode(
        mask_uint8,
        kernel,
        iterations=2
    )

    analysis_mask = (
        mask_eroded > 0
    )


    # --------------------------------
    # Difference
    # --------------------------------

    aligned_gray = cv2.cvtColor(
        aligned_after,
        cv2.COLOR_BGR2GRAY
    )

    before_smooth = cv2.GaussianBlur(
        before_gray,
        (7, 7),
        0
    )

    after_smooth = cv2.GaussianBlur(
        aligned_gray,
        (7, 7),
        0
    )

    difference = cv2.absdiff(
        before_smooth,
        after_smooth
    )

    difference[
        ~analysis_mask
    ] = 0


    valid_diff = difference[
        analysis_mask
    ]


    mean_diff = float(
        valid_diff.mean()
    )

    std_diff = float(
        valid_diff.std()
    )

    threshold = min(
        mean_diff
        + 2.0 * std_diff,
        255
    )


    change_mask = (
        difference
        >= threshold
    )

    change_mask = (
        change_mask
        & analysis_mask
    )


    # --------------------------------
    # Remove tiny regions
    # --------------------------------

    change_uint8 = (
        change_mask.astype(
            np.uint8
        ) * 255
    )

    num_labels, labels, stats, _ = (
        cv2.connectedComponentsWithStats(
            change_uint8,
            connectivity=8
        )
    )

    cleaned_mask = np.zeros_like(
        change_uint8
    )

    MIN_REGION_AREA = 150

    for label in range(
        1,
        num_labels
    ):

        area = stats[
            label,
            cv2.CC_STAT_AREA
        ]

        if area >= MIN_REGION_AREA:

            cleaned_mask[
                labels == label
            ] = 255


    final_mask = (
        cleaned_mask > 0
    )


    analysed_pixels = int(
        analysis_mask.sum()
    )

    changed_pixels = int(
        final_mask.sum()
    )


    change_ratio = (
        changed_pixels
        / analysed_pixels
        if analysed_pixels > 0
        else 0
    )


    if changed_pixels > 0:

        change_intensity = float(
            difference[
                final_mask
            ].mean()
            / 255.0
        )

    else:

        change_intensity = 0.0


    # --------------------------------
    # Surface change score
    # --------------------------------

    score = (
        0.70 * change_ratio
        +
        0.30 * change_intensity
    )

    score = float(
        np.clip(
            score,
            0,
            1
        )
    )


    return {

        "surface_change_score":
            score,

        "change_level":
            classify_surface_change(
                score
            ),

        "changed_area_ratio":
            float(
                change_ratio
            ),

        "change_intensity":
            float(
                change_intensity
            ),

        "registration_inlier_ratio":
            float(
                inlier_ratio
            ),

        "valid_overlap":
            float(
                valid_mask.mean()
            ),

        "good_matches":
            len(good_matches),

        "inliers":
            inliers
    }