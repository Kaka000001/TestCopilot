from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = ""


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str
    creator_id: Optional[int] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class EnvironmentCreate(BaseModel):
    project_id: int
    name: str
    base_url: Optional[str] = ""
    ui_url: Optional[str] = ""
    db_host: Optional[str] = ""
    db_port: Optional[int] = 3306
    db_user: Optional[str] = ""
    db_password: Optional[str] = ""
    db_name: Optional[str] = ""


class EnvironmentUpdate(BaseModel):
    name: Optional[str] = None
    base_url: Optional[str] = None
    ui_url: Optional[str] = None
    db_host: Optional[str] = None
    db_port: Optional[int] = None
    db_user: Optional[str] = None
    db_password: Optional[str] = None
    db_name: Optional[str] = None


class EnvironmentResponse(BaseModel):
    id: int
    project_id: int
    name: str
    base_url: str
    ui_url: str
    db_host: str
    db_port: int
    db_user: str
    db_password: str
    db_name: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True
