from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
from config import DATABASE_URL

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class SentimentRecord(Base):
    __tablename__ = "sentiments"
    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)
    sentiment = Column(String)

Base.metadata.create_all(bind=engine)
