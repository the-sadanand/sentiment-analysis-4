from models.db import SessionLocal, SentimentRecord

def summary():
    db = SessionLocal()
    rows = db.query(SentimentRecord).all()

    dist = {"positive":0,"negative":0,"neutral":0}
    timeline = []

    for r in rows:
        dist[r.sentiment]+=1
        timeline.append({
            "time": r.id,
            "positive": dist["positive"],
            "negative": dist["negative"],
            "neutral": dist["neutral"]
        })

    distribution = [{"label":k,"value":v} for k,v in dist.items()]

    return {"timeline": timeline, "distribution": distribution}
