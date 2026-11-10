"""Camada de dados - SQL (SQLite). Apenas CRUD, sem regras de negócio."""
import sqlite3
from contextlib import contextmanager

from easyshop.models import Customer


class CustomerRepository:
    def __init__(self, db_path: str):
        self._db_path = db_path
        self._create_table()

    @contextmanager
    def _connect(self):
        """Abre, faz commit/rollback e FECHA a conexão (o 'with' do sqlite3 não fecha)."""
        conn = sqlite3.connect(self._db_path)
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    def _create_table(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS customers (
                    id    INTEGER PRIMARY KEY AUTOINCREMENT,
                    name  TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
                """
            )

    def add(self, customer: Customer) -> Customer:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO customers (name, email) VALUES (?, ?)",
                (customer.name, customer.email),
            )
            customer.id = cur.lastrowid
        return customer

    def list_all(self) -> list[Customer]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, name, email FROM customers ORDER BY id"
            ).fetchall()
        return [Customer(id=r[0], name=r[1], email=r[2]) for r in rows]

    def delete(self, customer_id: int) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
