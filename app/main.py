from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.session import init_db
from app.api import auth, project, category, prompt

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=settings.API_PREFIX, tags=["认证"])
app.include_router(project.router, prefix=settings.API_PREFIX, tags=["项目"])
app.include_router(category.router, prefix=settings.API_PREFIX, tags=["分类"])
app.include_router(prompt.router, prefix=settings.API_PREFIX, tags=["提示词"])


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {"message": f"{settings.PROJECT_NAME} API is running", "version": settings.VERSION}


@app.get("/health")
def health():
    return {"status": "ok"}
