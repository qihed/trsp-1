from typing import List

from fastapi import FastAPI
from fastapi.responses import FileResponse

from models import User, Feedback

app = FastAPI()


@app.get("/")
async def read_root() -> FileResponse:
    return FileResponse("index.html")


@app.post("/calculate")
async def calculate(num1: float, num2: float) -> dict:
    result = num1 + num2
    return {"result": result}


example_user = User(name="Ваше Имя и Фамилия", id=1)


@app.get("/users")
async def get_user() -> User:
    return example_user

@app.post("/user")
async def create_user(user: User) -> dict:
    is_adult = bool(user.age is not None and user.age >= 18)
    return {"name": user.name, "age": user.age, "is_adult": is_adult}

feedbacks: List[Feedback] = []


@app.post("/feedback")
async def create_feedback(feedback: Feedback) -> dict:
    feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

