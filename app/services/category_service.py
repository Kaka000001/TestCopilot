from sqlalchemy.orm import Session
from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate


class CategoryService:
    @staticmethod
    def create(db: Session, data: CategoryCreate):
        category = Category(**data.model_dump())
        db.add(category)
        db.flush()
        db.refresh(category)
        return category

    @staticmethod
    def update(db: Session, category_id: int, data: CategoryUpdate):
        category = db.query(Category).filter(Category.id == category_id).first()
        if not category:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(category, key, value)
        db.flush()
        db.refresh(category)
        return category

    @staticmethod
    def delete(db: Session, category_id: int):
        category = db.query(Category).filter(Category.id == category_id).first()
        if category:
            children = db.query(Category).filter(Category.parent_id == category_id).all()
            for child in children:
                child.parent_id = None
            db.delete(category)
            db.flush()
            return True
        return False

    @staticmethod
    def get_by_id(db: Session, category_id: int):
        return db.query(Category).filter(Category.id == category_id).first()

    @staticmethod
    def list_all(db: Session):
        return db.query(Category).order_by(Category.sort_order, Category.id).all()

    @staticmethod
    def build_tree(all_categories):
        category_map = {}
        for cat in all_categories:
            category_map[cat.id] = {
                "id": cat.id,
                "name": cat.name,
                "parent_id": cat.parent_id,
                "sort_order": cat.sort_order,
                "created_at": cat.created_at,
                "children": [],
            }
        tree = []
        for cat in all_categories:
            node = category_map[cat.id]
            if cat.parent_id and cat.parent_id in category_map:
                category_map[cat.parent_id]["children"].append(node)
            else:
                tree.append(node)
        return tree
