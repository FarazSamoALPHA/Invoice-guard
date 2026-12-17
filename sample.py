"""Nakli demo data banata hai."""
import random

import pandas as pd


def make_data(n=100):
    random.seed(1)
    orders, invoices = [], []
    for i in range(n):
        po, qty, price = f"PO{i}", random.randint(1, 20), random.choice([5, 20, 100, 500])
        orders.append({"po_number": po, "quantity": qty, "unit_price": price})
        invoices.append({"invoice_id": f"INV{i}", "po_number": po,
                         "vendor": random.choice(["Alpha", "Beta", "Gamma"]),
                         "quantity": qty + (2 if i % 10 == 0 else 0), "unit_price": price})
    invoices.append(dict(invoices[1], invoice_id="INV-COPY"))
    return pd.DataFrame(orders), pd.DataFrame(invoices)
