from contextlib import asynccontextmanager
from fastapi import Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from app.shared.database import Base, engine
from app.modules.users.service import require_admin
from pathlib import Path

from fastapi import FastAPI

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.modules.courses import models as courses_models
from app.modules.courses.router import router as courses_router
from app.modules.schedule import models as schedule_models
from app.modules.schedule.router import router as schedule_router
from app.modules.users import models as users_models
from app.modules.users.router import router as users_router

@asynccontextmanager
async def lifespan(app):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="CRM Omuz API", lifespan=lifespan)


@app.exception_handler(IntegrityError)
async def conflict(request: Request, exc: IntegrityError):
    return JSONResponse(status_code=409, content={"detail": "Проверьте связи и уникальность записи"})


app.include_router(users_router)
app.include_router(courses_router, dependencies=[Depends(require_admin)])
app.include_router(schedule_router, dependencies=[Depends(require_admin)])

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
FRONTEND_DIR.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def home():
    index_file = FRONTEND_DIR / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}
