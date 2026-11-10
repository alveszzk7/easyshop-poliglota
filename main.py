"""Ponto de entrada: monta as camadas (injeção de dependência) e abre a UI."""
import os

from easyshop.business.services import CustomerService, ProductService
from easyshop.data.customer_repository import CustomerRepository
from easyshop.data.product_repository import ProductRepository
from easyshop.ui.app import App

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_files")


def main() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    customer_repo = CustomerRepository(os.path.join(DATA_DIR, "customers.sqlite"))  # SQL
    product_repo = ProductRepository(os.path.join(DATA_DIR, "products.json"))        # NoSQL
    app = App(ProductService(product_repo), CustomerService(customer_repo))
    app.mainloop()
    product_repo.close()


if __name__ == "__main__":
    main()
