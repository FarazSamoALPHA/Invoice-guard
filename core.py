import pandas as pd
from sklearn.ensemble import IsolationForest

ORDER_COLS = {"po_number", "quantity", "unit_price"}
INVOICE_COLS = {"invoice_id", "po_number", "vendor", "quantity", "unit_price"}


def check(orders, invoices):
    """Rules se ghaltiyan, ML se ajeeb amounts."""
    if ORDER_COLS - set(orders.columns) or INVOICE_COLS - set(invoices.columns):
        raise ValueError("CSV mein zaroori columns mojood nahi")
    data = invoices.merge(orders[list(ORDER_COLS)], on="po_number", how="left",
                          suffixes=("", "_po"))
    data["amount"] = data.quantity * data.unit_price
    duplicate = data.duplicated(["po_number", "quantity", "unit_price"])

    issues = []
    for row, is_dup in zip(data.itertuples(), duplicate):
        found = []
        if pd.isna(row.quantity_po):
            found.append("PO nahi mila")
        else:
            if row.quantity != row.quantity_po:
                found.append("Quantity mismatch")
            if row.unit_price != row.unit_price_po:
                found.append("Price mismatch")
        if is_dup:
            found.append("Duplicate ho sakta hai")
        issues.append(", ".join(found))
    data["issues"] = issues

    model = IsolationForest(contamination=0.05, random_state=42)
    data["unusual_amount"] = model.fit_predict(data[["amount"]]) == -1
    return data
