# schemas.py
from typing import Optional

from pydantic import BaseModel


class ProductSearchFilter(BaseModel):
    semantic_query: str

    colors: Optional[list[str]] = None

    uk_sizes: Optional[list[str]] = None

    global_sizes: Optional[list[str]] = None

    min_price: Optional[float] = None
    max_price: Optional[float] = None

    is_active: bool = True
    is_valid: bool = True


class ProductSearchRequest(BaseModel):
    products: list[ProductSearchFilter]