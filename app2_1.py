from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Feedback(BaseModel):
    name: str
    message: str

fake_db = []
@app.post("/feedback")
async def root(messege: Feedback):
    fake_db.append({"username": messege.name, "messege": messege.message})
    return {
    "message": "Feedback received. Thank you, " + messege.name + " ."
}