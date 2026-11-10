"""Camada de apresentação (Tkinter). Só fala com os Services."""
import tkinter as tk
from tkinter import messagebox, ttk

from easyshop.business.services import CustomerService, ProductService, ValidationError


class App(tk.Tk):
    def __init__(self, product_service: ProductService, customer_service: CustomerService):
        super().__init__()
        self.title("EasyShop - Persistência Poliglota")
        self.geometry("760x520")
        self._products = product_service
        self._customers = customer_service

        tabs = ttk.Notebook(self)
        tabs.pack(fill="both", expand=True, padx=8, pady=8)
        self._build_products_tab(tabs)
        self._build_customers_tab(tabs)
        self._refresh_products()
        self._refresh_customers()

    # ---------- Produtos (NoSQL) ----------
    def _build_products_tab(self, tabs: ttk.Notebook) -> None:
        frame = ttk.Frame(tabs, padding=10)
        tabs.add(frame, text="Produtos (NoSQL)")

        form = ttk.LabelFrame(frame, text="Novo produto", padding=8)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)

        self.p_name = tk.StringVar()
        self.p_price = tk.StringVar()
        ttk.Label(form, text="Nome:").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self.p_name).grid(row=0, column=1, sticky="ew", pady=2)
        ttk.Label(form, text="Preço:").grid(row=1, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self.p_price).grid(row=1, column=1, sticky="ew", pady=2)
        ttk.Label(form, text="Atributos:").grid(row=2, column=0, sticky="w", pady=2)
        self.p_attrs = ttk.Entry(form)
        self.p_attrs.grid(row=2, column=1, sticky="ew", pady=2)
        ttk.Label(
            form, text="Formato: chave=valor; chave=valor  (ex.: cor=azul; tamanho=M)",
            foreground="gray",
        ).grid(row=3, column=1, sticky="w")
        ttk.Button(form, text="Adicionar produto", command=self._add_product).grid(
            row=4, column=1, sticky="e", pady=(6, 0)
        )

        self.p_tree = ttk.Treeview(
            frame, columns=("id", "name", "price", "attrs"), show="headings"
        )
        for col, text, w in [("id", "ID", 40), ("name", "Nome", 180),
                             ("price", "Preço (R$)", 90), ("attrs", "Atributos", 380)]:
            self.p_tree.heading(col, text=text)
            self.p_tree.column(col, width=w, anchor="w")
        self.p_tree.pack(fill="both", expand=True, pady=(10, 0))

    def _add_product(self) -> None:
        try:
            self._products.register(self.p_name.get(), self.p_price.get(), self.p_attrs.get())
        except ValidationError as e:
            messagebox.showwarning("Validação", str(e))
            return
        self.p_name.set("")
        self.p_price.set("")
        self.p_attrs.delete(0, "end")
        self._refresh_products()

    def _refresh_products(self) -> None:
        self.p_tree.delete(*self.p_tree.get_children())
        for p in self._products.list_products():
            attrs = ", ".join(f"{k}: {v}" for k, v in p.attributes.items()) or "-"
            self.p_tree.insert("", "end", values=(p.id, p.name, f"{p.price:.2f}", attrs))

    # ---------- Clientes (SQL) ----------
    def _build_customers_tab(self, tabs: ttk.Notebook) -> None:
        frame = ttk.Frame(tabs, padding=10)
        tabs.add(frame, text="Clientes (SQL)")

        form = ttk.LabelFrame(frame, text="Novo cliente", padding=8)
        form.pack(fill="x")
        form.columnconfigure(1, weight=1)

        self.c_name = tk.StringVar()
        self.c_email = tk.StringVar()
        ttk.Label(form, text="Nome completo:").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self.c_name).grid(row=0, column=1, sticky="ew", pady=2)
        ttk.Label(form, text="E-mail:").grid(row=1, column=0, sticky="w", pady=2)
        ttk.Entry(form, textvariable=self.c_email).grid(row=1, column=1, sticky="ew", pady=2)
        ttk.Button(form, text="Adicionar cliente", command=self._add_customer).grid(
            row=2, column=1, sticky="e", pady=(6, 0)
        )

        self.c_tree = ttk.Treeview(frame, columns=("id", "name", "email"), show="headings")
        for col, text, w in [("id", "ID", 40), ("name", "Nome", 280), ("email", "E-mail", 300)]:
            self.c_tree.heading(col, text=text)
            self.c_tree.column(col, width=w, anchor="w")
        self.c_tree.pack(fill="both", expand=True, pady=(10, 0))

    def _add_customer(self) -> None:
        try:
            self._customers.register(self.c_name.get(), self.c_email.get())
        except ValidationError as e:
            messagebox.showwarning("Validação", str(e))
            return
        self.c_name.set("")
        self.c_email.set("")
        self._refresh_customers()

    def _refresh_customers(self) -> None:
        self.c_tree.delete(*self.c_tree.get_children())
        for c in self._customers.list_customers():
            self.c_tree.insert("", "end", values=(c.id, c.name, c.email))
