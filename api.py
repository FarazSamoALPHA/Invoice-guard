import io

import pandas as pd
from pathlib import Path

import requests
from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.staticfiles import StaticFiles

import ai
import core
import sample

app = FastAPI(title="Invoice Guard API")


def run_check(orders, invoices):
    try:
        data = core.check(orders, invoices)
    except (ValueError, TypeError) as error:
        raise HTTPException(400, str(error))
    flagged = data[(data.issues != "") | data.unusual_amount]
    # NaN JSON mein nahi jata, is liye None
    rows = flagged.astype(object).where(flagged.notna(), None).to_dict("records")
    return {"total": len(data), "flagged": rows}


@app.get("/demo")
def demo():
    return run_check(*sample.make_data())


@app.post("/check")
def check(orders: UploadFile = File(...), invoices: UploadFile = File(...)):
    try:
        tables = [pd.read_csv(io.BytesIO(f.file.read())) for f in (orders, invoices)]
    except (ValueError, UnicodeDecodeError):
        raise HTTPException(400, "CSV parhi nahi ja saki")
    return run_check(*tables)


@app.post("/explain")
def explain(rows: list[dict]):
    try:
        return {"text": ai.explain(f"Summarize these invoice problems: {rows[:15]}")}
    except requests.RequestException as error:
        raise HTTPException(503, f"Ollama error: {error}")


app.mount("/", StaticFiles(directory=Path(__file__).parent / "static", html=True))
