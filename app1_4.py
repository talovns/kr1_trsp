from fastapi import FastAPI
from models import User

user = User(name="Талов Никита Сергеевич", id=1)

app = FastAPI()
@app.get("/users")
async def root():
    return user
