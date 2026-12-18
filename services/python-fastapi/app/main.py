"""Expone los endpoints mínimos del servicio."""

from fastapi import FastAPI

app = FastAPI(title="Generated Service")


@app.get("/health")
def health() -> dict[str, bool]:
    """Comprueba que el servicio responde."""

    return {"ok": True}
