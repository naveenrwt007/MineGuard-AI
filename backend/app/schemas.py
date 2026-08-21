from typing import List, Optional
from pydantic import BaseModel, Field


class RiskPredictionRequest(BaseModel):

    zone_id: str

    slope_deg: float
    elevation_m: float
    aspect_deg: float

    rainfall_mm_h: float
    rainfall_6h_mm: float
    rainfall_24h_mm: float

    temperature_c: float
    vibration_g: float

    displacement_mm: float
    displacement_rate_mm_h: float

    strain_microstrain: float
    pore_pressure_kpa: float

    crack_score: float = Field(
        ge=0,
        le=1
    )

    surface_change_score: float = Field(
        ge=0,
        le=1
    )

    loose_rock_score: float = Field(
        ge=0,
        le=1
    )

    sensor_quality: float = Field(
        ge=0,
        le=1
    )


class RiskFactor(BaseModel):

    feature: str
    label: str
    value: float
    shap_value: float


class AlertResponse(BaseModel):

    alert: bool
    priority: Optional[str]
    message: str


class RiskPredictionResponse(BaseModel):

    zone_id: str

    probability: float
    risk_percent: float

    risk_level: str

    sensor_status: str

    warning: Optional[str]

    top_factors: List[RiskFactor]

    recommended_actions: List[str]

    alert: AlertResponse