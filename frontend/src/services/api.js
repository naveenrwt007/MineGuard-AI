const API_BASE_URL = "http://127.0.0.1:8000";


export async function checkBackendHealth() {

    const response = await fetch(
        `${API_BASE_URL}/health`
    );

    if (!response.ok) {
        throw new Error(
            "MineGuard backend is unavailable"
        );
    }

    return response.json();
}


export async function predictRisk(data) {

    const response = await fetch(
        `${API_BASE_URL}/api/predict`,
        {
            method: "POST",

            headers: {
                "Content-Type":
                    "application/json"
            },

            body: JSON.stringify(data)
        }
    );

    if (!response.ok) {

        const error = await response.json();

        throw new Error(
            error.detail ||
            "Risk prediction failed"
        );
    }

    return response.json();
}

export async function multimodalPredict(
    sensorData,
    crackImage,
    beforeImage,
    afterImage
) {

    const formData = new FormData();

    formData.append(
        "sensor_data",
        JSON.stringify(sensorData)
    );

    formData.append(
        "crack_image",
        crackImage
    );

    formData.append(
        "before_image",
        beforeImage
    );

    formData.append(
        "after_image",
        afterImage
    );


    const response = await fetch(
        `${API_BASE_URL}/api/multimodal-predict`,
        {
            method: "POST",
            body: formData
        }
    );


    if (!response.ok) {

        const error = await response.json();

        throw new Error(
            typeof error.detail === "string"
                ? error.detail
                : JSON.stringify(
                    error.detail
                )
        );
    }


    return response.json();
}