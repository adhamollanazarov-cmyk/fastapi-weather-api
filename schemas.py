from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class WeatherCreate(BaseModel):
    city: str
    country: str
    temperature_c: float
    feels_like_c: float
    humidity: int
    wind_kph: float
    condition: str
    icon: str


class WeatherResponse(WeatherCreate):
    id: int
    searched_at: datetime

    class Config:
        from_attributes = True
