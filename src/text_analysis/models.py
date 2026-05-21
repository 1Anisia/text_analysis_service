from pydantic import BaseModel, field_validator
from typing import Optional


class AnalyzeRequest(BaseModel):
    text: str

    @field_validator("text")
    @classmethod
    def text_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Текст не может быть пустым")
        if len(v) > 10000:
            raise ValueError("Текст не может быть длиннее 10000 символов")
        return v


class TaskResponse(BaseModel):
    id: str
    status: str
    language: Optional[str] = None
    sentiment: Optional[str] = None
    keywords: Optional[str] = None
    summary: Optional[str] = None
    created_at: str
    updated_at: Optional[str] = None


class CreateTaskResponse(BaseModel):
    task_id: str
    status: str