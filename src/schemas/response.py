from typing import Generic, TypeVar

from pydantic import BaseModel


DataType = TypeVar("DataType")


class ApiResponse(BaseModel, Generic[DataType]):
    success: bool
    statusCode: int
    message: str
    data: DataType | None = None


class PaginationMeta(BaseModel):
    page: int
    limit: int
    total: int
    totalPages: int
    hasNextPage: bool
    hasPreviousPage: bool


class PaginatedResponse(BaseModel, Generic[DataType]):
    success: bool
    statusCode: int
    message: str
    meta: PaginationMeta
    data: list[DataType]
