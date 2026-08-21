from fastapi import (
    APIRouter,
    HTTPException
)

from app.schemas import (
    RiskPredictionRequest,
    RiskPredictionResponse
)

from app.services.risk_service import (
    predict_risk
)


router = APIRouter(
    prefix="/api",
    tags=["Risk Prediction"]
)


@router.post(
    "/predict",
    response_model=RiskPredictionResponse
)
def predict(
    request: RiskPredictionRequest
):

    try:

        result = predict_risk(
            request.model_dump()
        )

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )