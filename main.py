from fastapi import FastAPI
from backend.database import Base, engine
from backend.api.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="VisionPulse AI Store Intelligence API",
    description="AI-powered CCTV analytics, event generation, and anomaly detection APIs.",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Welcome to VisionPulse AI Store Intelligence System",
        "docs": "/docs"
    }
