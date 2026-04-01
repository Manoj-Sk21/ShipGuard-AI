from fastapi import FastAPI
from weather_risk import get_weather_risk

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Supply Chain Risk API running"}

@app.get("/weather/{city}")
def weather(city: str):
    return get_weather_risk(city)