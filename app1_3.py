from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Number(BaseModel):
    num1: int
    num2: int


@app.post("/calculate")
async def root(data: Number):
    return {"result": data.num1 + data.num2}

# # либо если имелось ввиду query параметры:
# from fastapi import FastAPI
#
# app = FastAPI()
# @app.post("/calculate")
# async def root(num1: int, num2: int):
#     return {"result": num1 + num2}