from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PromptCreate(BaseModel):
    title: str
    content: str
    category_id: Optional[int] = None
    scenario: Optional[str] = ""


class PromptUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category_id: Optional[int] = None
    scenario: Optional[str] = None


class PromptResponse(BaseModel):
    id: int
    title: str
    content: str
    category_id: Optional[int] = None
    scenario: str
    creator_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
