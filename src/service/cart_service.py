from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from src.repositories.cart_repository import CartRepository
from src.repositories.product_repository import ProductRepository
from src.repositories.user_repository import UserRepository
from src.schemas.cart_schema import CartItemCreate, CartItemUpdate, CartResponse


cart_repository = CartRepository()
user_repository = UserRepository()
product_repository = ProductRepository()


def _get_user_or_404(db: Session, user_id: int):
    user = user_repository.get_by_id(db=db, item_id=user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


def _get_product_or_404(db: Session, product_id: int):
    product = product_repository.get_by_id(db=db, item_id=product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product


def _check_product_can_be_added(product, quantity: int) -> None:
    if not product.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product is not active",
        )
    if product.stock < quantity:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough stock available",
        )


def add_item_to_cart(db: Session, item_data: CartItemCreate):
    _get_user_or_404(db, item_data.user_id)
    product = _get_product_or_404(db, item_data.product_id)

    existing_item = cart_repository.get_user_product(
        db=db,
        user_id=item_data.user_id,
        product_id=item_data.product_id,
    )
    new_quantity = item_data.quantity
    if existing_item:
        new_quantity += existing_item.quantity

    _check_product_can_be_added(product, new_quantity)

    if existing_item:
        existing_item.quantity = new_quantity
        return cart_repository.update(db=db, item=existing_item)

    return cart_repository.create(
        db=db,
        user_id=item_data.user_id,
        product_id=item_data.product_id,
        quantity=item_data.quantity,
    )


def get_user_cart(db: Session, user_id: int) -> CartResponse:
    _get_user_or_404(db, user_id)
    items = cart_repository.get_user_cart(db=db, user_id=user_id)
    total_price = sum((item.product.price * item.quantity for item in items), Decimal("0"))
    total_items = sum(item.quantity for item in items)

    return CartResponse(
        user_id=user_id,
        items=items,
        total_items=total_items,
        total_price=total_price,
    )


def update_cart_item(
    db: Session,
    user_id: int,
    product_id: int,
    update_data: CartItemUpdate,
):
    _get_user_or_404(db, user_id)
    product = _get_product_or_404(db, product_id)
    _check_product_can_be_added(product, update_data.quantity)

    cart_item = cart_repository.get_user_product(
        db=db,
        user_id=user_id,
        product_id=product_id,
    )
    if not cart_item:
        return None

    cart_item.quantity = update_data.quantity
    return cart_repository.update(db=db, item=cart_item)


def delete_cart_item(db: Session, user_id: int, product_id: int) -> bool:
    _get_user_or_404(db, user_id)
    cart_item = cart_repository.get_user_product(
        db=db,
        user_id=user_id,
        product_id=product_id,
    )
    if not cart_item:
        return False

    cart_repository.delete(db=db, item=cart_item)
    return True


def clear_user_cart(db: Session, user_id: int) -> int:
    _get_user_or_404(db, user_id)
    return cart_repository.delete_user_cart(db=db, user_id=user_id)
