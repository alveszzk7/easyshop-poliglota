"""Modelos de domínio compartilhados entre as camadas."""
from dataclasses import dataclass, field


@dataclass
class Customer:
    """Cliente (armazenado no SQLite - dados estruturados)."""
    name: str
    email: str
    id: int | None = None


@dataclass
class Product:
    """Produto (armazenado no TinyDB - documento com atributos dinâmicos)."""
    name: str
    price: float
    attributes: dict[str, str] = field(default_factory=dict)
    id: int | None = None
