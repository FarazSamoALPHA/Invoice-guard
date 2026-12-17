# Invoice Guard

Matches invoices with purchase orders (rules) and flags unusual amounts (Isolation Forest).

## Run
```
python -m pip install -r requirements.txt
python -m uvicorn api:app
```
Open http://127.0.0.1:8000 (API docs: /docs). AI features need Ollama.

## Test
`python -m pytest`

## Limitations
Made-up sample data. CSV only. Isolation Forest always marks about 5% as unusual, so flags need human review.
