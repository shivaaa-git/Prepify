from datetime import datetime
from typing import List, Literal, Optional

from fastapi import File, UploadFile
from pydantic import BaseModel, EmailStr, Field, field_validator


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr = Field(...)
    password: str = Field(..., min_length=6, max_length=72)

    @field_validator("password")
    def validate_password(cls, v):
        if len(v.encode("utf-8")) > 72:
            raise ValueError("Password cannot exceed 72 bytes")
        return v


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class LoginResponse(Token):
    username: str


class Quiz_input(BaseModel):
    parsed_doc: str
    user_prompt: str


class QuizQuestion(BaseModel):
    question: str
    options: List[str] = Field(..., min_items=2)
    answer: str = Field(..., description="Correct answer key")
    explanation: str
    User_response: str = Field("", alias="User_response")


class QuizOutput(BaseModel):
    quiz: List[QuizQuestion] = Field(..., description="Generated MCQ questions.")


class IngestRequest(BaseModel):
    parsed_doc: str = Field(..., description="Document content to embed")
    user_prompt: Optional[str] = None
    id: Optional[str] = None


class ChatMessage(BaseModel):
    role: Literal["user", "assistant", "system"] = Field(..., description="Message sender role")
    content: str = Field(..., min_length=1, description="Message content")


class AI_chat_input(BaseModel):
    messages: List[ChatMessage] = Field(..., description="Conversation history")
    context: str = Field(..., description="Document context")
    session_id: str | None = Field(None, description="Chat session identifier")


class SessionCreate(BaseModel):
    pdf_id: int
    name: str = "New Chat"


class SessionResponse(BaseModel):
    id: str
    name: str
    created_at: datetime
    pdf_id: int


class MessageResponse(BaseModel):
    id: int
    role: str
    content: str
    created_at: datetime


class pdf_input(BaseModel):
    file: UploadFile = File(..., description="PDF file to ingest.")


class NoteInfo(BaseModel):
    id: int
    filename: str
    created_at: datetime


class VapiConfigRequest(BaseModel):
    name: str
    job_role: str
    experience: str
    level: str
