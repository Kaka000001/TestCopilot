import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.session import SessionLocal, init_db
from app.models.user import User
from app.core.security import get_password_hash


def main():
    init_db()
    db = SessionLocal()
    try:
        existing = db.query(User).filter(User.username == "admin").first()
        if existing:
            print("admin user already exists")
            return
        admin = User(
            username="admin",
            hashed_password=get_password_hash("admin123"),
            nickname="管理员",
            role="admin",
            status=1,
        )
        db.add(admin)
        db.commit()
        print("admin user created (username: admin, password: admin123)")
    finally:
        db.close()


if __name__ == "__main__":
    main()
