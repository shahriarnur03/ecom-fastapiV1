from typing import Any, Generic, TypeVar

from sqlalchemy.orm import Session

ModelType = TypeVar("ModelType")


class BaseRepository(Generic[ModelType]):
    model: type[ModelType]

    def __init__(self, model: type[ModelType]):
        self.model = model

    def create(self, db: Session, **data: Any) -> ModelType:
        item = self.model(**data)
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    def get_all(self, db: Session, page: int, limit: int):
        offset = (page - 1) * limit
        query = db.query(self.model)
        return {
            "items": query.offset(offset).limit(limit).all(),
            "total": query.count(),
        }

    def get_by_id(self, db: Session, item_id: int) -> ModelType | None:
        return db.query(self.model).filter(self.model.id == item_id).first()

    def update(self, db: Session, item: ModelType) -> ModelType:
        db.commit()
        db.refresh(item)
        return item

    def delete(self, db: Session, item: ModelType) -> None:
        db.delete(item)
        db.commit()
