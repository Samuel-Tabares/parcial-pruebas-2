# RecargaYa SAS — Módulo de cálculo de recargas

Módulo de cálculo del valor final de recargas de celular para RecargaYa SAS.
Construido con TDD, expone una API REST con FastAPI y se prueba con pytest,
pytest-bdd y Locust.

## Reglas de negocio

- El monto de la recarga debe estar entre **$1.000 y $50.000** (inclusive).
  Fuera de ese rango la recarga se rechaza con `MontoFueraDeRango`.
- Recargas de **$10.000 o más** reciben **10%** de datos de bonificación.
- Recargas de **$30.000 o más** reciben **25%** de datos de bonificación.
- Los usuarios con plan **premium** obtienen **5% adicional** sobre cualquier
  bonificación existente. Si la recarga no genera bonificación base, premium
  no agrega nada.

| Monto              | Bono base | Bono premium |
| ------------------ | --------- | ------------ |
| 1.000 – 9.999      | 0%        | 0%           |
| 10.000 – 29.999    | 10%       | 15%          |
| 30.000 – 50.000    | 25%       | 30%          |

## Estructura del repositorio

```
src/recargaya/        Modulo principal (calculadora y API)
tests/                Pruebas unitarias, de limites y de la API
features/             Escenarios BDD en Gherkin
docs/                 Tabla de casos de prueba
locustfile.py         Prueba de carga
.github/workflows/    Pipeline de GitHub Actions
```

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Cómo ejecutar cada tipo de prueba

### Todas las pruebas (unitarias + BDD + API)
```bash
pytest -v
```

### Solo pruebas unitarias del cálculo
```bash
pytest tests/test_calculadora.py -v
```

### Pruebas de valores límite y particiones de equivalencia
```bash
pytest tests/test_limites.py -v
```

### Pruebas de la API REST
```bash
pytest tests/test_api.py -v
```

### Escenarios BDD (Gherkin)
```bash
pytest tests/test_bdd_recargas.py -v
```

### Prueba de carga con Locust (P95 < 300ms, 30 usuarios)

En una terminal levanta la API:

```bash
PYTHONPATH=src uvicorn recargaya.api:app --host 127.0.0.1 --port 8000
```

En otra terminal corre Locust:

```bash
locust -f locustfile.py --host http://127.0.0.1:8000 \
  --headless -u 30 -r 30 -t 30s --only-summary
```

El script termina con `exit code 0` si el P95 es menor a 300 ms y no hubo
fallos. Si el P95 supera el umbral termina con código 2.

## API REST

Levantar el servidor:

```bash
PYTHONPATH=src uvicorn recargaya.api:app --reload
```

Documentación interactiva: <http://127.0.0.1:8000/docs>

Endpoint principal:

```bash
curl -X POST http://127.0.0.1:8000/recargas \
  -H "Content-Type: application/json" \
  -d '{"monto": 20000, "es_premium": true}'
```

Respuesta:

```json
{
  "monto": 20000,
  "es_premium": true,
  "bono_porcentaje": 15,
  "valor_bono": 3000,
  "valor_final": 23000
}
```

## Pipeline

Cada `push` y cada `pull_request` ejecuta el workflow definido en
`.github/workflows/ci.yml`, que corre las pruebas con pytest y luego la
prueba de carga con Locust contra una instancia local de la API.

## Documentación adicional

- [Tabla de casos de prueba (partición de equivalencia y BVA)](docs/tabla_casos_prueba.md)
- [Escenarios BDD](features/recargas.feature)
