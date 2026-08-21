from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.risk import (
    router as risk_router
)

from app.routes.vision import (
    router as vision_router
)

from app.routes.multimodal import (
    router as multimodal_router
)

app = FastAPI(
    title="MineGuard AI API",

    description=(
        "AI-Based Rockfall Prediction "
        "and Alert System for Open-Pit Mines"
    ),

    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)


app.include_router(
    risk_router
)

app.include_router(
    vision_router
)

app.include_router(
    multimodal_router
)

@app.get("/")
def root():

    return {
        "project": "MineGuard AI",

        "problem_statement":
            "PS #71",

        "status":
            "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",

        "risk_model":
            "loaded",

        "api_version":
            "1.0.0"
    }