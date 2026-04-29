from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.deps import get_current_user
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.schemas.common import ApiResponse
from app.services.category_service import CategoryService
from app.models.user import User

router = APIRouter()


@router.get("/categories", response_model=ApiResponse)
def list_categories(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    all_cats = CategoryService.list_all(db)
    tree = CategoryService.build_tree(all_cats)
    return ApiResponse(data=tree)


@router.post("/categories", response_model=ApiResponse)
def create_category(data: CategoryCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    category = CategoryService.create(db, data)
    return ApiResponse(data=CategoryResponse.model_validate(category).model_dump())


@router.put("/categories/{category_id}", response_model=ApiResponse)
def update_category(category_id: int, data: CategoryUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    category = CategoryService.update(db, category_id, data)
    if not category:
        raise HTTPException(status_code=404, detail="分类不存在")
    return ApiResponse(data=CategoryResponse.model_validate(category).model_dump())


@router.delete("/categories/{category_id}", response_model=ApiResponse)
def delete_category(category_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ok = CategoryService.delete(db, category_id)
    if not ok:
        raise HTTPException(status_code=404, detail="分类不存在")
    return ApiResponse(message="删除成功")
