from sqlalchemy.orm import Session
from app.models.prompt import Prompt
from app.schemas.prompt import PromptCreate, PromptUpdate


class PromptService:
    @staticmethod
    def create(db: Session, data: PromptCreate, creator_id: int):
        prompt = Prompt(
            title=data.title,
            content=data.content,
            category_id=data.category_id,
            scenario=data.scenario or "",
            creator_id=creator_id,
        )
        db.add(prompt)
        db.flush()
        db.refresh(prompt)
        return prompt

    @staticmethod
    def update(db: Session, prompt_id: int, data: PromptUpdate):
        prompt = db.query(Prompt).filter(Prompt.id == prompt_id).first()
        if not prompt:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(prompt, key, value)
        db.flush()
        db.refresh(prompt)
        return prompt

    @staticmethod
    def delete(db: Session, prompt_id: int):
        prompt = db.query(Prompt).filter(Prompt.id == prompt_id).first()
        if prompt:
            db.delete(prompt)
            db.flush()
            return True
        return False

    @staticmethod
    def get_by_id(db: Session, prompt_id: int):
        return db.query(Prompt).filter(Prompt.id == prompt_id).first()

    @staticmethod
    def list_prompts(db: Session, page: int = 1, page_size: int = 10, keyword: str = "", category_id: int = None):
        query = db.query(Prompt)
        if keyword:
            query = query.filter(Prompt.title.contains(keyword))
        if category_id is not None:
            query = query.filter(Prompt.category_id == category_id)
        total = query.count()
        items = query.order_by(Prompt.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
        return items, total
