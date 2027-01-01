from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field

from app.anomaly import find_anomalies
from app.recall_summary import summarise
from app.security import require_service_key

app = FastAPI(title="TraceChain AI")
protected = [Depends(require_service_key)]


class Readings(BaseModel):
    readings: list[float] = Field(min_length=1, max_length=5000)
    minC: float
    maxC: float


class Holder(BaseModel):
    name: str = Field(max_length=120)
    city: str = Field(max_length=80)
    boxes: int = Field(ge=0)
    acknowledged: bool


class Recall(BaseModel):
    batchCode: str = Field(max_length=40)
    holders: list[Holder] = Field(max_length=500)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/anomalies", dependencies=protected)
def anomalies(body: Readings):
    return find_anomalies(body.readings, body.minC, body.maxC)


@app.post("/recall-summary", dependencies=protected)
def recall_summary(body: Recall):
    holders = [h.model_dump() for h in body.holders]
    return {"summary": summarise(body.batchCode, holders)}
