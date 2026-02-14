from fastapi import APIRouter
from models.db import SessionLocal, SentimentRecord
from services.sentiment_analyzer import analyze
from services.aggregator import summary
from services.alerting import check_alert

router = APIRouter()

@router.post("/ingest")
def ingest(data: dict):
    text = data.get("text","")
    sentiment = analyze(text)

    db = SessionLocal()
    rec = SentimentRecord(text=text, sentiment=sentiment)
    db.add(rec)
    db.commit()

    check_alert(sentiment)

    return {"sentiment": sentiment}

@router.get("/summary")
def get_summary():
    return summary()

@router.get("/recent")
def recent():
    db = SessionLocal()
    rows = db.query(SentimentRecord).order_by(SentimentRecord.id.desc()).limit(10).all()
    return [{"text":r.text,"sentiment":r.sentiment} for r in rows]
