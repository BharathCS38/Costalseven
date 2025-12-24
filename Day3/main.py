from bson import ObjectId
from fastapi import FastAPI
from configurations import collection 
from database.model import Item
from typing import List
from datetime import datetime

app = FastAPI()
@app.get("/")
async def read_root():
    return {"Hello": "World"}

def serialize_product(product):
    product["_id"] = str(product["_id"])
    return product



#------------------endpoint to search products by name------------------#

@app.get("/search")
def search_products(q: str):
    products = collection.find(
        {"name": {"$regex": q, "$options": "i"}}
    )
    return [serialize_product(p) for p in products]

#------------------endpoint to get all products------------------#

@app.get("/products")
def get_all_products():
    products = collection.find()
    return [serialize_product(p) for p in products]



@app.post("/products")
def create_product(item: Item):
    product = {
        "name": item.name,
        "price": item.price,
        "comment": [c.dict() for c in item.comment],
        "created_at": datetime.utcnow(),
        "is_deleted": False,
        "deleted_at": None
    }
    result = collection.insert_one(product)
    return str(result.inserted_id)

#------------------endpoint to update product by id------------------#

@app.put("/products/{id}")
def update_product(id: str, price: float, name: str,comment: List[Item]=[]):
    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"price": price, "name": name, "comment": [c.dict() for c in comment]}}
    )
    return "Product updated"


#------------------endpoint to delete product by id------------------#
@app.delete("/products/{id}")
def delete_product(id: str):
     result = collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {
            "is_deleted": True,
            "deleted_at": datetime.utcnow()
        }}
    )
     if result.modified_count == 1:
        return "Product soft deleted"
