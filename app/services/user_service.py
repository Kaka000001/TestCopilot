from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash, verify_password


class UserService:
    @staticmethod
    def authenticate(db: Session, username: str, password: str):
        user = db.query(User).filter(User.username == username).first()
        if not user or not verify_password(password, user.hashed_password):
            return None
        return user

    @staticmethod
    def get_by_id(db: Session, user_id: int):
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def get_by_username(db: Session, username: str):
        return db.query(User).filter(User.username == username).first()

    @staticmethod
    def create(db: Session, data: UserCreate, creator_id: int = None):
        user = User(
            username=data.username,
            hashed_password=get_password_hash(data.password),
            nickname=data.nickname or data.username,
            role=data.role or "tester",
        )
        db.add(user)
        db.flush()
        db.refresh(user)
        return user

    @staticmethod
    def update(db: Session, user_id: int, data: UserUpdate):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(user, key, value)
        db.flush()
        db.refresh(user)
        return user

    @staticmethod
    def reset_password(db: Session, user_id: int, new_password: str):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return None
        user.hashed_password = get_password_hash(new_password)
        db.flush()
        db.refresh(user)
        return user

    @staticmethod
    def delete(db: Session, user_id: int):
        user = db.query(User).filter(User.id == user_id).first()
        if user:
            db.delete(user)
            db.flush()
            return True
        return False

    @staticmethod
    def list_users(db: Session, page: int = 1, page_size: int = 10, keyword: str = ""):
        query = db.query(User)
        if keyword:
            query = query.filter(User.username.contains(keyword) | User.nickname.contains(keyword))
        total = query.count()
        items = query.order_by(User.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
        return items, total
