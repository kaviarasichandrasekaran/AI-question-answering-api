from pydantic import BaseModel


class QuestionRequest(BaseModel):
    question: str


class ChatUpdateRequest(BaseModel):
    question: str | None = None
    answer: str | None = None