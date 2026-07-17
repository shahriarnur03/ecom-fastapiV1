from sqlalchemy.orm import Session

from src.repositories.product_repository import ProductRepository
from src.schemas.product_schema import ProductCreate, ProductUpdate


repository = ProductRepository()


def create_product(db: Session, product_data: ProductCreate):
    return repository.create(
        db=db,
        name=product_data.name,
        description=product_data.description,
        price=product_data.price,
        stock=product_data.stock,
        is_active=product_data.is_active,
    )


def get_products(db: Session, page: int, limit: int):
    return repository.get_all(db=db, page=page, limit=limit)


def get_product_by_id(db: Session, product_id: int):
    return repository.get_by_id(db=db, item_id=product_id)


def update_product(db: Session, product_id: int, update_data: ProductUpdate):
    product = repository.get_by_id(db=db, item_id=product_id)
    if not product:
        return None

    update_fields = update_data.model_dump(exclude_unset=True)
    for field, value in update_fields.items():
        setattr(product, field, value)

    return repository.update(db=db, item=product)
