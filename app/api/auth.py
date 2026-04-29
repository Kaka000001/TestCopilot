from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.security import create_access_token
from app.core.deps import get_current_user, require_admin
from app.schemas.user import LoginRequest, TokenResponse, UserCreate, UserUpdate, UserResponse, ResetPasswordRequest
from app.schemas.common import ApiResponse
from app.services.user_service import UserService
from app.models.user import User

router = APIRouter()


@router.post("/login", response_model=ApiResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = UserService.authenticate(db, data.username, data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    token = create_access_token(data={"sub": str(user.id), "role": user.role})
    return ApiResponse(data=TokenResponse(access_token=token).model_dump())


@router.get("/me", response_model=ApiResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return ApiResponse(data=UserResponse.model_validate(current_user).model_dump())


@router.get("/users", response_model=ApiResponse)
def list_users(page: int = 1, page_size: int = 10, keyword: str = "", db: Session = Depends(get_db), current_user: User = Depends(require_admin)):
    items, total = UserService.list_users(db, page, page_size, keyword)
    return ApiResponse(data={
        "items": [UserResponse.model_validate(u).model_dump() for u in items],
        "total": total,
        "page": page,
        "page_size": page_size,
    })


@router.post("/users", response_model=ApiResponse)
def create_user(data: UserCreate, db: Session = Depends(get_db), current_user: User = Depends(require_admin)):
    existing = UserService.get_by_username(db, data.username)
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")
    user = UserService.create(db, data, creator_id=current_user.id)
    return ApiResponse(data=UserResponse.model_validate(user).model_dump())


@router.put("/users/{user_id}", response_model=ApiResponse)
def update_user(user_id: int, data: UserUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_admin)):
    user = UserService.update(db, user_id, data)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return ApiResponse(data=UserResponse.model_validate(user).model_dump())


@router.delete("/users/{user_id}", response_model=ApiResponse)
def delete_user(user_id: int, db: Session = Depends(get_db), current_user: User = Depends(require_admin)):
    if user_id == current_user.id:
        raise HTTPException(status_code=400, detail="不能删除自己")
    ok = UserService.delete(db, user_id)
    if not ok:
        raise HTTPException(status_code=404, detail="用户不存在")
    return ApiResponse(message="删除成功")


@router.post("/users/{user_id}/reset-password", response_model=ApiResponse)
def reset_password(user_id: int, data: ResetPasswordRequest, db: Session = Depends(get_db), current_user: User = Depends(require_admin)):
    user = UserService.reset_password(db, user_id, data.new_password)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return ApiResponse(message="密码重置成功")
