from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.repositories.user_repository import UserRepository
from src.schemas.user_schema import UserCreate


repository = UserRepository()


def create_user(db: Session, user_data: UserCreate):
    existing_user = repository.get_by_email(db, user_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already exists",
        )

    return repository.create(
        db=db,
        name=user_data.name,
        email=user_data.email,
    )


def get_users(db: Session, page: int, limit: int):
    return repository.get_all(db=db, page=page, limit=limit)


def get_user_by_id(db: Session, user_id: int):
    return repository.get_by_id(db=db, item_id=user_id)
