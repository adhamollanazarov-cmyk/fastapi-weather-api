from sqlalchemy.orm import Session
from sqlalchemy import func
import models, schemas


def create_weather_record(db: Session, data: schemas.WeatherCreate):
    record = models.WeatherRecord(**data.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_history(db: Session, limit: int = 20):
    return (
        db.query(models.WeatherRecord)
        .order_by(models.WeatherRecord.searched_at.desc())
        .limit(limit)
        .all()
    )


def get_city_history(db: Session, city: str):
    return (
        db.query(models.WeatherRecord)
        .filter(func.lower(models.WeatherRecord.city) == city.lower())
        .order_by(models.WeatherRecord.searched_at.desc())
        .all()
    )


def clear_history(db: Session):
    db.query(models.WeatherRecord).delete()
    db.commit()
