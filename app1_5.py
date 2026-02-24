from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int


@app.post("/login")
async def root(user: User):
    flag = False
    if(user.age>=18):
        flag = True
    return {
        "name" : user.name,
        "age" : user.age,
        "is_adult" : flag
    }