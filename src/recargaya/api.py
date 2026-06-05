from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from recargaya.calculadora import calcular_recarga, MontoFueraDeRango


app = FastAPI(title="RecargaYa SAS", version="0.1.0")


class RecargaRequest(BaseModel):
    monto: int = Field(..., description="Monto de la recarga en pesos colombianos")
    es_premium: bool = Field(default=False, description="Indica si el usuario tiene plan premium")


class RecargaResponse(BaseModel):
    monto: int
    es_premium: bool
    bono_porcentaje: int
    valor_bono: int
    valor_final: int


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/recargas", response_model=RecargaResponse)
def procesar_recarga(payload: RecargaRequest):
    try:
        resultado = calcular_recarga(payload.monto, es_premium=payload.es_premium)
    except MontoFueraDeRango as exc:
        raise HTTPException(status_code=422, detail=str(exc))
    return resultado
