from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from src.core.response import paginated_response, success_response
from src.db.deps import get_db
from src.schemas.response import ApiResponse, PaginatedResponse
from src.schemas.user_schema import UserCreate, UserResponse
from src.service import user_service


router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "/",
    response_model=ApiResponse[UserResponse],
    response_model_exclude_none=True,
    status_code=status.HTTP_201_CREATED,
)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    created_user = user_service.create_user(db, user)
    return success_response(
        message="User created successfully",
        data=created_user,
        status_code=status.HTTP_201_CREATED,
    )


@router.get("/", response_model=PaginatedResponse[UserResponse])
def get_users(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    result = user_service.get_users(db, page=page, limit=limit)
    return paginated_response(
        message="Users retrieved successfully",
        data=result["items"],
        page=page,
        limit=limit,
        total=result["total"],
    )


@router.get(
    "/{user_id}",
    response_model=ApiResponse[UserResponse],
    response_model_exclude_none=True,
)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_service.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return success_response(message="User retrieved successfully", data=user)
