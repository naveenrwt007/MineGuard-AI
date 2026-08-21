from pathlib import Path
import shutil
import uuid

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from app.services.vision_service import (
    analyze_crack_image,
    analyze_surface_change
)


router = APIRouter(
    prefix="/api",
    tags=["Vision Analysis"]
)


TEMP_DIR = (
    Path(__file__).resolve()
    .parents[2]
    / "temp"
)

TEMP_DIR.mkdir(
    parents=True,
    exist_ok=True
)


ALLOWED_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png"
}


def save_upload(
    upload: UploadFile
):

    extension = (
        Path(
            upload.filename or ""
        ).suffix.lower()
    )

    if extension not in ALLOWED_EXTENSIONS:

        raise HTTPException(
            status_code=400,
            detail=(
                "Only JPG, JPEG and PNG "
                "images are supported."
            )
        )

    filename = (
        f"{uuid.uuid4().hex}"
        f"{extension}"
    )

    path = (
        TEMP_DIR
        / filename
    )

    with path.open(
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            upload.file,
            buffer
        )

    return path


@router.post(
    "/analyze-image"
)
def analyze_image(
    image: UploadFile = File(...)
):

    image_path = None

    try:

        image_path = save_upload(
            image
        )

        result = analyze_crack_image(
            image_path
        )

        return {
            "filename":
                image.filename,

            "analysis":
                result
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        if (
            image_path is not None
            and image_path.exists()
        ):
            image_path.unlink()


@router.post(
    "/surface-change"
)
def surface_change(
    before_image: UploadFile = File(...),
    after_image: UploadFile = File(...)
):

    before_path = None
    after_path = None

    try:

        before_path = save_upload(
            before_image
        )

        after_path = save_upload(
            after_image
        )

        result = analyze_surface_change(
            before_path,
            after_path
        )

        return {
            "before_filename":
                before_image.filename,

            "after_filename":
                after_image.filename,

            "analysis":
                result
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    finally:

        if (
            before_path is not None
            and before_path.exists()
        ):
            before_path.unlink()

        if (
            after_path is not None
            and after_path.exists()
        ):
            after_path.unlink()