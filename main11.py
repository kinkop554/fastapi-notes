from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse

from exception import ProductNotFoundError
from routers.products import router as products_router

app = FastAPI()
app.include_router(products_router)

@app.exсeption_handler(ProductNotFoundError)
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
@app.include_router(products_router)