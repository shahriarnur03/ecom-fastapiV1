from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from src.core.response import paginated_response, success_response
from src.db.deps import get_db
from src.schemas.product_schema import ProductCreate, ProductResponse, ProductUpdate
from src.schemas.response import ApiResponse, PaginatedResponse
from src.service import product_service


router = APIRouter(prefix="/products", tags=["Products"])


@router.post(
    "/",
    response_model=ApiResponse[ProductResponse],
    response_model_exclude_none=True,
    status_code=status.HTTP_201_CREATED,
)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    created_product = product_service.create_product(db, product)
    return success_response(
        message="Product created successfully",
        data=created_product,
        status_code=status.HTTP_201_CREATED,
    )


@router.get("/", response_model=PaginatedResponse[ProductResponse])
def get_products(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    result = product_service.get_products(db, page=page, limit=limit)
    return paginated_response(
        message="Products retrieved successfully",
        data=result["items"],
        page=page,
        limit=limit,
        total=result["total"],
    )


@router.get(
    "/{product_id}",
    response_model=ApiResponse[ProductResponse],
    response_model_exclude_none=True,
)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = product_service.get_product_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    return success_response(message="Product retrieved successfully", data=product)


@router.patch(
    "/{product_id}",
    response_model=ApiResponse[ProductResponse],
    response_model_exclude_none=True,
)
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db),
):
    updated_product = product_service.update_product(db, product_id, product)
    if not updated_product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")

    return success_response(
        message="Product updated successfully",
        data=updated_product,
    )
