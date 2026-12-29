from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class BookingRequest(BaseModel):
    name: str
    day: str
    time: str

@app.get("/")
def home():
    return {"message": "Dental Bot API is running"}

@app.post("/booking")
def booking(request: BookingRequest):
    return {
        "status": "pending",
        "patient": request.name,
        "day": request.day,
        "time": request.time,
        "booked": False
    }