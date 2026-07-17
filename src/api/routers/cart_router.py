from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from src.core.response import success_response
from src.db.deps import get_db
from src.schemas.cart_schema import CartItemCreate, CartItemResponse, CartItemUpdate, CartResponse
from src.schemas.response import ApiResponse
from src.service import cart_service


router = APIRouter(prefix="/carts", tags=["Carts"])


@router.post(
    "/items",
    response_model=ApiResponse[CartItemResponse],
    response_model_exclude_none=True,
    status_code=status.HTTP_201_CREATED,
)
def add_item_to_cart(item: CartItemCreate, db: Session = Depends(get_db)):
    cart_item = cart_service.add_item_to_cart(db, item)
    return success_response(
        message="Product added to cart successfully",
        data=cart_item,
        status_code=status.HTTP_201_CREATED,
    )


@router.get(
    "/users/{user_id}",
    response_model=ApiResponse[CartResponse],
    response_model_exclude_none=True,
)
def get_user_cart(user_id: int, db: Session = Depends(get_db)):
    cart = cart_service.get_user_cart(db, user_id)
    return success_response(message="Cart retrieved successfully", data=cart)


@router.patch(
    "/users/{user_id}/items/{product_id}",
    response_model=ApiResponse[CartItemResponse],
    response_model_exclude_none=True,
)
def update_cart_item(
    user_id: int,
    product_id: int,
    item: CartItemUpdate,
    db: Session = Depends(get_db),
):
    updated_item = cart_service.update_cart_item(db, user_id, product_id, item)
    if not updated_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cart item not found")

    return success_response(message="Cart item updated successfully", data=updated_item)


@router.delete(
    "/users/{user_id}/items/{product_id}",
    response_model=ApiResponse[None],
    response_model_exclude_none=True,
)
def delete_cart_item(user_id: int, product_id: int, db: Session = Depends(get_db)):
    deleted = cart_service.delete_cart_item(db, user_id, product_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cart item not found")

    return success_response(message="Cart item deleted successfully")


@router.delete(
    "/users/{user_id}",
    response_model=ApiResponse[None],
    response_model_exclude_none=True,
)
def clear_user_cart(user_id: int, db: Session = Depends(get_db)):
    cart_service.clear_user_cart(db, user_id)
    return success_response(message="Cart cleared successfully")
