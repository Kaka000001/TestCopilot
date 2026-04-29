from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.deps import get_current_user
from app.schemas.prompt import PromptCreate, PromptUpdate, PromptResponse
from app.schemas.common import ApiResponse
from app.services.prompt_service import PromptService
from app.models.user import User

router = APIRouter()


@router.get("/prompts", response_model=ApiResponse)
def list_prompts(page: int = 1, page_size: int = 10, keyword: str = "", category_id: int = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    items, total = PromptService.list_prompts(db, page, page_size, keyword, category_id)
    return ApiResponse(data={
        "items": [PromptResponse.model_validate(p).model_dump() for p in items],
        "total": total,
        "page": page,
        "page_size": page_size,
    })


@router.post("/prompts", response_model=ApiResponse)
def create_prompt(data: PromptCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    prompt = PromptService.create(db, data, creator_id=current_user.id)
    return ApiResponse(data=PromptResponse.model_validate(prompt).model_dump())


@router.get("/prompts/{prompt_id}", response_model=ApiResponse)
def get_prompt(prompt_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    prompt = PromptService.get_by_id(db, prompt_id)
    if not prompt:
        raise HTTPException(status_code=404, detail="提示词不存在")
    return ApiResponse(data=PromptResponse.model_validate(prompt).model_dump())


@router.put("/prompts/{prompt_id}", response_model=ApiResponse)
def update_prompt(prompt_id: int, data: PromptUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    prompt = PromptService.update(db, prompt_id, data)
    if not prompt:
        raise HTTPException(status_code=404, detail="提示词不存在")
    return ApiResponse(data=PromptResponse.model_validate(prompt).model_dump())


@router.delete("/prompts/{prompt_id}", response_model=ApiResponse)
def delete_prompt(prompt_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    ok = PromptService.delete(db, prompt_id)
    if not ok:
        raise HTTPException(status_code=404, detail="提示词不存在")
    return ApiResponse(message="删除成功")
