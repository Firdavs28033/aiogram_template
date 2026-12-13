from contextlib import asynccontextmanager
from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, Query, Response
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select, text
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from packages.shared.config import get_settings
from packages.shared.db import get_db, get_engine
from packages.shared.models import Task, User
from .auth import TelegramUser, get_identity


@asynccontextmanager
async def lifespan(app: FastAPI):
    get_settings()  # Fail startup for missing configuration; never print secrets.
    yield
    get_engine().dispose()


app = FastAPI(title="Telegram Mini App API", version="2.0.0", lifespan=lifespan)


@app.middleware("http")
async def private_responses(request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


def current_user(
    identity: TelegramUser = Depends(get_identity),
    db: Session = Depends(get_db),
) -> TelegramUser:
    statement = insert(User).values(
        id=identity.id, first_name=identity.first_name, username=identity.username
    )
    db.execute(statement.on_conflict_do_update(
        index_elements=[User.id],
        set_={"first_name": identity.first_name, "username": identity.username},
    ))
    db.commit()
    return identity


class TaskInput(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=200)


class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    completed: bool


class TaskOutput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    completed: bool
    created_at: datetime


@app.get("/healthz")
def health():
    return {"status": "ok"}


@app.get("/readyz")
def ready(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(503, "Database unavailable") from None
    return {"status": "ready"}


@app.get("/api/me", response_model=TelegramUser)
def me(user: TelegramUser = Depends(current_user)):
    return user


@app.get("/api/tasks", response_model=list[TaskOutput])
def list_tasks(
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0, le=100000),
    user: TelegramUser = Depends(current_user),
    db: Session = Depends(get_db),
):
    return db.scalars(select(Task).where(Task.owner_id == user.id)
                      .order_by(Task.id.desc()).offset(offset).limit(limit)).all()


@app.post("/api/tasks", response_model=TaskOutput, status_code=201)
def create_task(
    body: TaskInput,
    user: TelegramUser = Depends(current_user),
    db: Session = Depends(get_db),
):
    task = Task(owner_id=user.id, title=body.title)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def owned_task(task_id: int, user_id: int, db: Session) -> Task:
    task = db.scalar(select(Task).where(Task.id == task_id, Task.owner_id == user_id))
    if task is None:
        raise HTTPException(404, "Task not found")
    return task


@app.patch("/api/tasks/{task_id}", response_model=TaskOutput)
def update_task(
    task_id: int, body: TaskUpdate,
    user: TelegramUser = Depends(current_user), db: Session = Depends(get_db),
):
    task = owned_task(task_id, user.id, db)
    task.completed = body.completed
    db.commit()
    db.refresh(task)
    return task


@app.delete("/api/tasks/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    user: TelegramUser = Depends(current_user), db: Session = Depends(get_db),
):
    db.delete(owned_task(task_id, user.id, db))
    db.commit()
    return Response(status_code=204)
