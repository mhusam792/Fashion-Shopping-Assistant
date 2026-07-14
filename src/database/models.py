from typing import Optional

from pgvector.sqlalchemy import Vector
from sqlalchemy import Column, Text
from sqlalchemy.dialects.postgresql import ARRAY
from sqlmodel import Field, Relationship, SQLModel


class Product(SQLModel, table=True):
    __tablename__ = "products"

    id: Optional[int] = Field(default=None, primary_key=True)

    sku: str = Field(index=True, unique=True)
    product_code: Optional[str] = None

    url: str
    url_name: Optional[str] = None

    name: str
    description: Optional[str] = None

    color: Optional[str] = None
    size: Optional[str] = None

    price: Optional[str] = None
    price_type: Optional[str] = None
    price_value: Optional[float] = None

    images: list[str] = Field(sa_column=Column(ARRAY(Text), nullable=True))

    available_global_sizes: list[str] = Field(
        sa_column=Column(ARRAY(Text), nullable=True)
    )

    available_uk_sizes: list[str] = Field(sa_column=Column(ARRAY(Text), nullable=True))

    is_active: bool = True
    is_valid: bool = True

    embeddings: list["ProductEmbedding"] = Relationship(back_populates="product")


class ProductEmbedding(SQLModel, table=True):
    __tablename__ = "product_embeddings"

    id: Optional[int] = Field(default=None, primary_key=True)

    product_id: int = Field(foreign_key="products.id")

    chunk_index: int = 0
    chunk_text: str

    embedding: list[float] = Field(sa_column=Column(Vector(384)))

    embedding_model: Optional[str] = None

    product: Product = Relationship(back_populates="embeddings")
