"""Camada de dados - NoSQL de documentos (TinyDB, arquivo JSON)."""
from tinydb import TinyDB

from easyshop.models import Product


class ProductRepository:
    def __init__(self, db_path: str):
        self._db = TinyDB(db_path, encoding="utf-8", ensure_ascii=False)
        self._products = self._db.table("products")

    def add(self, product: Product) -> Product:
        doc = {
            "name": product.name,
            "price": product.price,
            "attributes": product.attributes,  # schema livre
        }
        product.id = self._products.insert(doc)
        return product

    def list_all(self) -> list[Product]:
        return [
            Product(
                id=doc.doc_id,
                name=doc["name"],
                price=doc["price"],
                attributes=doc.get("attributes", {}),
            )
            for doc in self._products.all()
        ]

    def delete(self, product_id: int) -> None:
        self._products.remove(doc_ids=[product_id])

    def close(self) -> None:
        self._db.close()
