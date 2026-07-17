from decimal import Decimal

from sqlalchemy.orm import Session

from src.db.models.product_model import Product
from src.repositories.base_repository import BaseRepository


class ProductRepository(BaseRepository[Product]):
    def __init__(self):
        super().__init__(Product)

    def create(
        self,
        db: Session,
        name: str,
        description: str | None,
        price: Decimal,
        stock: int,
        is_active: bool,
    ) -> Product:
        return super().create(
            db,
            name=name,
            description=description,
            price=price,
            stock=stock,
            is_active=is_active,
        )
