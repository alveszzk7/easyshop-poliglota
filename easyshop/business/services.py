"""Camada de negócio - validações e orquestração."""
import re
import sqlite3

from easyshop.data.customer_repository import CustomerRepository
from easyshop.data.product_repository import ProductRepository
from easyshop.models import Customer, Product

_EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class ValidationError(Exception):
    """Erro de regra de negócio exibível ao usuário."""


class CustomerService:
    def __init__(self, repo: CustomerRepository):
        self._repo = repo

    def register(self, name: str, email: str) -> Customer:
        name, email = name.strip(), email.strip().lower()
        if len(name.split()) < 2:
            raise ValidationError("Informe o nome completo (nome e sobrenome).")
        if not _EMAIL_RE.match(email):
            raise ValidationError("E-mail inválido.")
        try:
            return self._repo.add(Customer(name=name, email=email))
        except sqlite3.IntegrityError:
            raise ValidationError("Já existe um cliente com este e-mail.")

    def list_customers(self) -> list[Customer]:
        return self._repo.list_all()


class ProductService:
    def __init__(self, repo: ProductRepository):
        self._repo = repo

    @staticmethod
    def parse_attributes(text: str) -> dict[str, str]:
        """Converte 'cor=azul; tamanho=M' em dicionário (também aceita vírgula/quebra de linha)."""
        attrs: dict[str, str] = {}
        for part in re.split(r"[;,\n]", text):
            part = part.strip()
            if not part:
                continue
            if "=" not in part:
                raise ValidationError(
                    f"Atributo '{part}' inválido. Use o formato chave=valor."
                )
            key, value = (s.strip() for s in part.split("=", 1))
            if not key:
                raise ValidationError("Atributo sem nome de chave.")
            attrs[key] = value
        return attrs

    def register(self, name: str, price_text: str, attributes_text: str = "") -> Product:
        name = name.strip()
        if not name:
            raise ValidationError("Informe o nome do produto.")
        try:
            price = float(price_text.strip().replace(",", "."))
        except ValueError:
            raise ValidationError("Preço inválido.")
        if price < 0:
            raise ValidationError("O preço não pode ser negativo.")
        attrs = self.parse_attributes(attributes_text)
        return self._repo.add(Product(name=name, price=price, attributes=attrs))

    def list_products(self) -> list[Product]:
        return self._repo.list_all()
