from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.deps import get_current_user
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse, EnvironmentCreate, EnvironmentUpdate, EnvironmentResponse
from app.schemas.common import ApiResponse
from app.services.project_service import ProjectService, EnvironmentService
from app.models.user import User

router = APIRouter()


@router.get("/projects", response_model=ApiResponse)
def list_projects(page: int = 1, page_size: int = 10, keyword: str = "", db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    items, total = ProjectService.list_projects(db, page, page_size, keyword)
    return ApiResponse(data={
        "items": [ProjectResponse.model_validate(p).model_dump() for p in items],
        "total": total,
        "page": page,
        "page_size": page_size,
    })


@router.post("/projects", response_model=ApiResponse)
def create_project(data: ProjectCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project = ProjectService.create(db, data, creator_id=current_user.id)
    return ApiResponse(data=ProjectResponse.model_validate(project).model_dump())


@router.get("/projects/{project_id}", response_model=ApiResponse)
def get_project(project_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project = ProjectService.get_by_id(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return ApiResponse(data=ProjectResponse.model_validate(project).model_dump())


@router.put("/projects/{project_id}", response_model=ApiResponse)
def update_project(project_id: int, data: ProjectUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    project = ProjectService.update(db, project_id, data)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return ApiResponse(data=ProjectResponse.model_validate(project).model_dump())


@router.delete("/projects/{project_id}", response_model=ApiResponse)
def delete_project(project_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ok = ProjectService.delete(db, project_id)
    if not ok:
        raise HTTPException(status_code=404, detail="项目不存在")
    return ApiResponse(message="删除成功")


@router.get("/projects/{project_id}/environments", response_model=ApiResponse)
def list_environments(project_id: int, page: int = 1, page_size: int = 10, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    items, total = EnvironmentService.list_by_project(db, project_id, page, page_size)
    return ApiResponse(data={
        "items": [EnvironmentResponse.model_validate(e).model_dump() for e in items],
        "total": total,
        "page": page,
        "page_size": page_size,
    })


@router.post("/environments", response_model=ApiResponse)
def create_environment(data: EnvironmentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    env = EnvironmentService.create(db, data)
    return ApiResponse(data=EnvironmentResponse.model_validate(env).model_dump())


@router.put("/environments/{env_id}", response_model=ApiResponse)
def update_environment(env_id: int, data: EnvironmentUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    env = EnvironmentService.update(db, env_id, data)
    if not env:
        raise HTTPException(status_code=404, detail="环境不存在")
    return ApiResponse(data=EnvironmentResponse.model_validate(env).model_dump())


@router.delete("/environments/{env_id}", response_model=ApiResponse)
def delete_environment(env_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ok = EnvironmentService.delete(db, env_id)
    if not ok:
        raise HTTPException(status_code=404, detail="环境不存在")
    return ApiResponse(message="删除成功")
