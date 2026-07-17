from sqlalchemy.orm import Session, joinedload

from src.db.models.cart_model import CartItem
from src.repositories.base_repository import BaseRepository


class CartRepository(BaseRepository[CartItem]):
    def __init__(self):
        super().__init__(CartItem)

    def create(
        self,
        db: Session,
        user_id: int,
        product_id: int,
        quantity: int,
    ) -> CartItem:
        return super().create(
            db,
            user_id=user_id,
            product_id=product_id,
            quantity=quantity,
        )

    def get_user_cart(self, db: Session, user_id: int) -> list[CartItem]:
        return (
            db.query(CartItem)
            .options(joinedload(CartItem.product))
            .filter(CartItem.user_id == user_id)
            .all()
        )

    def get_user_product(
        self,
        db: Session,
        user_id: int,
        product_id: int,
    ) -> CartItem | None:
        return (
            db.query(CartItem)
            .filter(CartItem.user_id == user_id, CartItem.product_id == product_id)
            .first()
        )

    def delete_user_cart(self, db: Session, user_id: int) -> int:
        deleted_count = db.query(CartItem).filter(CartItem.user_id == user_id).delete()
        db.commit()
        return deleted_count
