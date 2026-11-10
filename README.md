# EasyShop – Persistência Poliglota (Python)

## Integrantes do grupo
- Kaue Alves Naback
- Vinicius de Souza Freira
- Kauã de Castro Oliveira

Protótipo com **dois bancos locais** no mesmo app:

| Domínio | Paradigma | Tecnologia | Arquivo |
|---|---|---|---|
| Clientes | SQL relacional | `sqlite3` | `data_files/customers.sqlite` |
| Produtos | NoSQL de documentos | `TinyDB` | `data_files/products.json` |

## Executar
```bash
pip install tinydb
python main.py
```
Testes: `python -m unittest test_easyshop -v`

## Arquitetura em camadas
```
easyshop/
  models.py                     # Customer, Product
  ui/app.py                     # Apresentação (Tkinter, 2 abas) – só chama Services
  business/services.py          # Negócio: validações e orquestração
  data/customer_repository.py   # Dados: CRUD SQLite
  data/product_repository.py    # Dados: CRUD TinyDB
main.py                         # Composição / injeção de dependências
```

## Por que poliglota?
- **Clientes**: tabela com `PRIMARY KEY`, `NOT NULL` e `UNIQUE(email)` – consistência estrita.
- **Produtos**: cada documento tem `attributes` livres. Ex.: camisa `{cor, tamanho}`, notebook `{cpu, ram, garantia}`; novos tipos de produto não exigem `ALTER TABLE`.

Atributos são digitados como `chave=valor; chave=valor`.
