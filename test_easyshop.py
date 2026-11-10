import os
import tempfile
import unittest

from easyshop.business.services import CustomerService, ProductService, ValidationError
from easyshop.data.customer_repository import CustomerRepository
from easyshop.data.product_repository import ProductRepository


class PolyglotTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.customers = CustomerService(CustomerRepository(os.path.join(self.tmp.name, "c.sqlite")))
        self.prod_repo = ProductRepository(os.path.join(self.tmp.name, "p.json"))
        self.products = ProductService(self.prod_repo)

    def tearDown(self):
        self.prod_repo.close()
        self.tmp.cleanup()

    def test_products_with_different_attributes(self):
        self.products.register("Camisa", "49,90", "cor=azul; tamanho=M")
        self.products.register("Notebook", "3500", "cpu=i7; ram=16GB; garantia=24m")
        self.products.register("Caneta", "2")
        items = self.products.list_products()
        self.assertEqual(len(items), 3)
        self.assertEqual(items[0].attributes, {"cor": "azul", "tamanho": "M"})
        self.assertEqual(items[1].attributes["ram"], "16GB")
        self.assertEqual(items[2].attributes, {})

    def test_customer_crud_and_validation(self):
        self.customers.register("Maria Silva", "Maria@Ex.com")
        self.assertEqual(self.customers.list_customers()[0].email, "maria@ex.com")
        with self.assertRaises(ValidationError):
            self.customers.register("Maria Silva", "maria@ex.com")  # duplicado
        with self.assertRaises(ValidationError):
            self.customers.register("Maria", "x@y.com")  # sem sobrenome
        with self.assertRaises(ValidationError):
            self.customers.register("João Souza", "invalido")

    def test_product_validation(self):
        with self.assertRaises(ValidationError):
            self.products.register("", "10")
        with self.assertRaises(ValidationError):
            self.products.register("X", "abc")
        with self.assertRaises(ValidationError):
            self.products.register("X", "10", "semigual")


if __name__ == "__main__":
    unittest.main()
