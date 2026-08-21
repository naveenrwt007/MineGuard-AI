from pathlib import Path
from typing import Annotated
import json

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from pydantic import ValidationError

from app.schemas import (
    RiskPredictionRequest
)

from app.routes.vision import (
    save_upload
)

from app.services.multimodal_service import (
    multimodal_prediction
)


router = APIRouter(
    prefix="/api",
    tags=["Multimodal Analysis"]
)


@router.post(
    "/multimodal-predict"
)
def multimodal_predict(

    sensor_data: Annotated[
        str,
        Form(...)
    ],

    crack_image: Annotated[
        UploadFile,
        File(...)
    ],

    before_image: Annotated[
        UploadFile,
        File(...)
    ],

    after_image: Annotated[
        UploadFile,
        File(...)
    ]
):

    crack_path = None
    before_path = None
    after_path = None

    try:

        # ----------------------------
        # Parse JSON sensor data
        # ----------------------------

        try:

            parsed_data = json.loads(
                sensor_data
            )

        except json.JSONDecodeError:

            raise HTTPException(
                status_code=400,
                detail=(
                    "sensor_data must be "
                    "valid JSON."
                )
            )


        # ----------------------------
        # Validate using our schema
        # ----------------------------

        try:

            validated = (
                RiskPredictionRequest(
                    **parsed_data
                )
            )

        except ValidationError as e:

            raise HTTPException(
                status_code=422,
                detail=e.errors()
            )


        sensor_dict = (
            validated.model_dump()
        )


        # ----------------------------
        # Save uploaded images
        # ----------------------------

        crack_path = save_upload(
            crack_image
        )

        before_path = save_upload(
            before_image
        )

        after_path = save_upload(
            after_image
        )


        # ----------------------------
        # Run MineGuard pipeline
        # ----------------------------

        result = multimodal_prediction(
            sensor_dict,
            crack_path,
            before_path,
            after_path
        )

        return result


    except HTTPException:

        raise


    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


    finally:

        for path in [
            crack_path,
            before_path,
            after_path
        ]:

            if (
                path is not None
                and path.exists()
            ):
                path.unlink()