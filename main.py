from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db, engine
import models, schemas, crud
import httpx
import os
from dotenv import load_dotenv

load_dotenv()

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Weather API",
    description="Real-time weather data with search history",
    version="1.0.0"
)

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
WEATHER_BASE_URL = "http://api.weatherapi.com/v1/current.json"


@app.get("/")
def root():
    return {"message": "Weather API is running", "docs": "/docs"}


@app.get("/weather/{city}", response_model=schemas.WeatherResponse)
async def get_weather(city: str, db: Session = Depends(get_db)):
    """Get current weather for a city and save to history."""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                WEATHER_BASE_URL,
                params={"key": WEATHER_API_KEY, "q": city, "aqi": "no"}
            )
            if response.status_code == 400:
                raise HTTPException(status_code=404, detail=f"City '{city}' not found")
            response.raise_for_status()
            data = response.json()
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="Weather service unavailable")

    weather_data = schemas.WeatherCreate(
        city=data["location"]["name"],
        country=data["location"]["country"],
        temperature_c=data["current"]["temp_c"],
        feels_like_c=data["current"]["feelslike_c"],
        humidity=data["current"]["humidity"],
        wind_kph=data["current"]["wind_kph"],
        condition=data["current"]["condition"]["text"],
        icon=data["current"]["condition"]["icon"],
    )

    saved = crud.create_weather_record(db, weather_data)
    return saved


@app.get("/history", response_model=list[schemas.WeatherResponse])
def get_history(limit: int = 20, db: Session = Depends(get_db)):
    """Get last N weather searches."""
    return crud.get_history(db, limit=limit)


@app.get("/history/{city}", response_model=list[schemas.WeatherResponse])
def get_city_history(city: str, db: Session = Depends(get_db)):
    """Get weather search history for a specific city."""
    records = crud.get_city_history(db, city=city)
    if not records:
        raise HTTPException(status_code=404, detail=f"No history found for '{city}'")
    return records


@app.delete("/history")
def clear_history(db: Session = Depends(get_db)):
    """Clear all search history."""
    crud.clear_history(db)
    return {"message": "History cleared successfully"}
