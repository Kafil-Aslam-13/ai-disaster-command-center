from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Disaster Command Center")


class HealthResponse(BaseModel):
    status: str


@app.get("/", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="Healthy")
