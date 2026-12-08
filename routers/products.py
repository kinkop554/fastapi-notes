from fastapi import APIRouter,Depends,HTTPException


from database import get_db
from schemas import Product,ProductResponse,MessageResponse
from service import(
    get_product_service,
    create_product_service,
    update_product_service,
    delete_product_service
)
router = APIRouter(
    prefix="/products",
    tags=["products"]
)

@router.exсeption_handler(ProductNotFoundError)
def product_not_found_hendler(
        request: Request,
        exc: ProductNotFoundError
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": "Товар не найден",
        }
    )
@router.post("/products",status_code=201,response_model=ProductResponse)
def create_product(product: Product,db = Depends(get_db)):
    create_product = create_product_service(db,product)

    return dict(create_product)

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int,db = Depends(get_db)):
    product = get_product_service(db,product_id)

    return dict(product)

@router.put("/products/{product_id}",response_model=ProductResponse)
def update_product(product_id: int, product: Product,db = Depends(get_db)):
    updated_product = update_product_service(db,product_id, product)
    return dict(updated_product)
@router.delete("/products/{product_id}", response_model=MessageResponse)
def delete_product(product_id: int,db = Depends(get_db)):
    return delete_product_service(db,product_id)