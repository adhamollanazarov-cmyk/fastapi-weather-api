from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from database import Base


class WeatherRecord(Base):
    __tablename__ = "weather_records"

    id           = Column(Integer, primary_key=True, index=True)
    city         = Column(String, index=True)
    country      = Column(String)
    temperature_c = Column(Float)
    feels_like_c  = Column(Float)
    humidity     = Column(Integer)
    wind_kph     = Column(Float)
    condition    = Column(String)
    icon         = Column(String)
    searched_at  = Column(DateTime(timezone=True), server_default=func.now())
