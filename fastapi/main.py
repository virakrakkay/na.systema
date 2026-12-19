"""FastAPI service for the NA System project."""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from pymongo.errors import PyMongoError

import db

app = FastAPI(
    title="NA System API",
    description="User CRUD API backed by MongoDB.",
    version="1.0.0",
)


class UserCreate(BaseModel):
    username: str = Field(..., min_length=1, max_length=100)
    password: str = Field(..., min_length=1, max_length=100)


class UserOut(BaseModel):
    id: str
    username: str


def database_error() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        detail="Database is not available",
    )


@app.get("/")
def home():
    return {"message": "Chanvireak"}


@app.get("/health")
def health():
    return {"status": "ok", "database": "ok" if db.ping() else "unavailable"}


@app.get("/users", response_model=list[UserOut])
def get_users():
    try:
        return db.read_user()
    except PyMongoError as exc:
        raise database_error() from exc


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: str):
    try:
        user = db.find_user(user_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PyMongoError as exc:
        raise database_error() from exc

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate):
    try:
        user_id = db.create_user(payload.username, payload.password)
    except PyMongoError as exc:
        raise database_error() from exc
    return {"id": user_id, "username": payload.username}


@app.put("/users/{user_id}", response_model=UserOut)
def update_user(user_id: str, payload: UserCreate):
    try:
        updated = db.update_user(user_id, payload.username, payload.password)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PyMongoError as exc:
        raise database_error() from exc

    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, "username": payload.username}


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: str):
    try:
        deleted = db.delete_user(user_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PyMongoError as exc:
        raise database_error() from exc

    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
