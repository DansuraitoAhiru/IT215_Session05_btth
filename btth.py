from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

class CreateProduct(BaseModel):
    id: int
    name: str = Field(min_length=1)
    price: float = Field(gt = 0)

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

@app.post("/product", status_code=201)
def create_product(new_product: CreateProduct):
    if new_product.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Tên sản phẩm không được để trống"
        )
    
    products.append({
        "id": new_product.id,
        "name": new_product.name,
        "price": new_product.price
    })
    return {
        "message": "Thêm sản phẩm thành công",
        "data": new_product
    }

@app.get("/products")
def get_products():
    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products
    }

@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Xóa sản phẩm thành công"}
        
    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
