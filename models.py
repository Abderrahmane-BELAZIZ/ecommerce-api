# models.py
from pydantic import BaseModel, Field
from typing import Optional


# ── Used for POST — creating a new product ───────────────────────────────────
class Product(BaseModel):
    name:        str   = Field(..., min_length=1, max_length=200)
    description: str   = Field(..., min_length=1)
    price:       float = Field(..., gt=0, description="Must be greater than 0")
    category:    str   = Field(..., min_length=1)
    brand:       str   = Field(default="Unknown")
    sku:         str   = Field(default="")
    in_stock:    bool  = True
    stock_count: int   = Field(default=0, ge=0)
    rating:      float = Field(default=0.0, ge=0.0, le=5.0)
    tags:        list  = Field(default=[])


# ── Used for PUT — updating an existing product ──────────────────────────────
# Every field is Optional — you only send the fields you want to change.
class ProductUpdate(BaseModel):
    name:        Optional[str]   = None
    description: Optional[str]   = None
    price:       Optional[float] = Field(default=None, gt=0)
    category:    Optional[str]   = None
    brand:       Optional[str]   = None
    in_stock:    Optional[bool]  = None
    stock_count: Optional[int]   = Field(default=None, ge=0)
    rating:      Optional[float] = Field(default=None, ge=0.0, le=5.0)
    tags:        Optional[list]  = None


# ── Converts a MongoDB document into a JSON-friendly dict ────────────────────
def product_helper(product: dict) -> dict:
    """
    MongoDB stores each document's ID as an ObjectId — a special 12-byte
    type that can't be serialized to JSON directly.
    This function converts it to a string so FastAPI can return it.
    """
    return {
        "id":          str(product["_id"]),
        "name":        product.get("name", ""),
        "description": product.get("description", ""),
        "price":       product.get("price", 0.0),
        "category":    product.get("category", ""),
        "brand":       product.get("brand", "Unknown"),
        "sku":         product.get("sku", ""),
        "in_stock":    product.get("in_stock", True),
        "stock_count": product.get("stock_count", 0),
        "rating":      product.get("rating", 0.0),
        "tags":        product.get("tags", []),
    }
