from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()

# # есть еще такая штука где val_number - это функция которая обрабатывает значение игнорируя дефолтную валидацию
# class Model(BaseModel):
#     number: Annotated[int, PlainValidator(val_number)]
class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    messege: str = Field(min_length=10, max_length=100)

    @field_validator("messege")
    @classmethod
    def check_ban_word(cls, value):
        forbidden = ["кринж", "рофл", "вайб"]
        text = value.lower()
        for word in forbidden:
            if word in text:
                raise ValueError("Использование недопустимых слов")
        return value

feedbacks = []

# response_model - что возвращается пользователю(как шаблон для ответа)

@app.post("/feedback")
async def root(messege: Feedback):
    feedbacks.append(messege)
    return {"message": f"Спасибо, {messege.name}! Ваш отзыв сохранён."}
