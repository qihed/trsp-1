from typing import Optional

from pydantic import BaseModel, Field, field_validator


class User(BaseModel):
    """Модель пользователя для заданий 1.4 и 1.5.

    Поля:
    - name: имя пользователя
    - id: идентификатор (используется в задании 1.4, может отсутствовать)
    - age: возраст (используется в задании 1.5, может отсутствовать)
    """

    name: str
    id: Optional[int] = None
    age: Optional[int] = None


FORBIDDEN_WORDS = ("кринж", "рофл", "вайб")


class Feedback(BaseModel):
    """Модель отзыва для заданий 2.1 и 2.2 с валидацией."""

    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_forbidden_words(cls, value: str) -> str:
        lowered = value.lower()
        if any(word in lowered for word in FORBIDDEN_WORDS):
            raise ValueError("Использование недопустимых слов")
        return value

