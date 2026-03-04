from fastapi import FastAPI

app = FastAPI(title="Eval-First RAG Platform")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/query")
def query() -> dict[str, object]:
    return {"answer": "stub", "sources": []}
