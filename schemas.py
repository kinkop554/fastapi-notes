from pydantic import BaseModel,Field
class Product(BaseModel):
    name: str = Field(min_length=1)
    price: int = Field(ge=0)
    stock: int = Field(ge=0)
    category: str = Field(min_length=3)

class ProductResponse (BaseModel):
    id: int
    name: str = Field(min_length=1)
    price: int = Field(ge=0)
    stock: int = Field(ge=0)
    category: str = Field(min_length=3)
class MessageResponse(BaseModel):
    message: str