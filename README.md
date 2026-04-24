# 🌤 Weather API

Real-time weather data REST API built with **FastAPI** and **PostgreSQL**.  
Fetches live weather from [WeatherAPI.com](https://www.weatherapi.com/) and stores search history in a database.

## Tech Stack

- **Python 3.11+**
- **FastAPI** — web framework
- **PostgreSQL** — database
- **SQLAlchemy** — ORM
- **httpx** — async HTTP client
- **WeatherAPI.com** — weather data source

## Endpoints

| Method | Endpoint          | Description                           |
| ------ | ----------------- | ------------------------------------- |
| GET    | `/`               | Health check                          |
| GET    | `/weather/{city}` | Get current weather + save to history |
| GET    | `/history`        | Get last 20 searches                  |
| GET    | `/history/{city}` | Get history for specific city         |
| DELETE | `/history`        | Clear all history                     |

---

## 📸 Screenshots

🔹 Swagger UI
![Swagger UI](images/swagger.png)

---

### 🔹 API Response (/weather/Tashkent)

![API Response](images/api_response.png)

---

### 🔹 Database (weather_records table)

![Database](images/database.png)

## Setup

### 1. Clone & install dependencies

```bash
git clone <your-repo-url>
cd weather-api
pip install -r requirements.txt
```

### 2. Get free API key

Go to [weatherapi.com](https://www.weatherapi.com/) → Sign up → Copy your API key

### 3. Configure environment

```bash
cp .env.example .env
# Edit .env and add your values
```

### 4. Create PostgreSQL database

```sql
CREATE DATABASE weather_db;
```

### 5. Run the server

```bash
uvicorn main:app --reload
```

### 6. Open API docs

Visit: [http://localhost:8000/docs](http://localhost:8000/docs)

## Example Request

```bash
curl http://localhost:8000/weather/Tashkent
```

## Example Response

```json
{
  "id": 1,
  "city": "Tashkent",
  "country": "Uzbekistan",
  "temperature_c": 28.5,
  "feels_like_c": 27.1,
  "humidity": 35,
  "wind_kph": 14.4,
  "condition": "Sunny",
  "icon": "//cdn.weatherapi.com/weather/64x64/day/113.png",
  "searched_at": "2025-04-24T10:00:00Z"
}
```

![alt text](image.png)![alt text](image-1.png)![alt text](image-2.png)
