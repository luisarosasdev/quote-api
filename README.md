# Quote API

REST API built with FastAPI and SQLite.

## Endpoints
- `GET /` health check
- `GET /cotizar?horas=25` recommends a package and saves the quote
- `GET /historial` lists saved quotes

## Run
    pip install fastapi uvicorn
    uvicorn main:app --reload

Docs: http://127.0.0.1:8000/docs