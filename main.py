from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from ai_engine import generate_outfit

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserInput(BaseModel):
    occasion: str
    mood: str
    budget: str
    weather: str

@app.get("/")
def home():
    return {"message": "StyleSense AI Hackathon API Running"}

@app.post("/recommend")
def recommend(data: UserInput):
    result = generate_outfit(
        data.occasion,
        data.mood,
        data.budget,
        data.weather
    )
    return {"outfit": result}
