from exception import ProductNotFoundError

from crud import (
    find_product,
    create_product_db,
    update_product_db,
    delete_product_db
                  )

def get_product_service(db,product_id: int):
    product = find_product(db,product_id)

    if product is None:
        raise ProductNotFoundError()
    return product

def create_product_service(db,product):
    return create_product_db(db,product)
def update_product_service(db,product_id: int, product):
    updated_product = update_product_db(db,product_id,product)
    if updated_product is None:
        raise ProductNotFoundError()
    return updated_product
def delete_product_service(db,product_id: int):
    deleted = delete_product_db(db,product_id)
    if deleted is False:
        raise ProductNotFoundError()
    return {"message": "Товар удален"}