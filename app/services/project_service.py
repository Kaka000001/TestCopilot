from sqlalchemy.orm import Session
from app.models.project import Project, Environment
from app.schemas.project import ProjectCreate, ProjectUpdate, EnvironmentCreate, EnvironmentUpdate


class ProjectService:
    @staticmethod
    def create(db: Session, data: ProjectCreate, creator_id: int):
        project = Project(name=data.name, description=data.description or "", creator_id=creator_id)
        db.add(project)
        db.flush()
        db.refresh(project)
        return project

    @staticmethod
    def update(db: Session, project_id: int, data: ProjectUpdate):
        project = db.query(Project).filter(Project.id == project_id).first()
        if not project:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(project, key, value)
        db.flush()
        db.refresh(project)
        return project

    @staticmethod
    def delete(db: Session, project_id: int):
        project = db.query(Project).filter(Project.id == project_id).first()
        if project:
            db.delete(project)
            db.flush()
            return True
        return False

    @staticmethod
    def get_by_id(db: Session, project_id: int):
        return db.query(Project).filter(Project.id == project_id).first()

    @staticmethod
    def list_projects(db: Session, page: int = 1, page_size: int = 10, keyword: str = ""):
        query = db.query(Project)
        if keyword:
            query = query.filter(Project.name.contains(keyword))
        total = query.count()
        items = query.order_by(Project.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
        return items, total


class EnvironmentService:
    @staticmethod
    def create(db: Session, data: EnvironmentCreate):
        env = Environment(**data.model_dump())
        db.add(env)
        db.flush()
        db.refresh(env)
        return env

    @staticmethod
    def update(db: Session, env_id: int, data: EnvironmentUpdate):
        env = db.query(Environment).filter(Environment.id == env_id).first()
        if not env:
            return None
        update_data = data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(env, key, value)
        db.flush()
        db.refresh(env)
        return env

    @staticmethod
    def delete(db: Session, env_id: int):
        env = db.query(Environment).filter(Environment.id == env_id).first()
        if env:
            db.delete(env)
            db.flush()
            return True
        return False

    @staticmethod
    def get_by_id(db: Session, env_id: int):
        return db.query(Environment).filter(Environment.id == env_id).first()

    @staticmethod
    def list_by_project(db: Session, project_id: int, page: int = 1, page_size: int = 10):
        query = db.query(Environment).filter(Environment.project_id == project_id)
        total = query.count()
        items = query.order_by(Environment.id.desc()).offset((page - 1) * page_size).limit(page_size).all()
        return items, total
