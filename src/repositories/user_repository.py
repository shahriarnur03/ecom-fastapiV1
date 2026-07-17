from sqlalchemy.orm import Session

from src.db.models.user_model import User
from src.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User)

    def create(self, db: Session, name: str, email: str) -> User:
        return super().create(db, name=name, email=email)

    def get_by_email(self, db: Session, email: str) -> User | None:
        return db.query(User).filter(User.email == email).first()
