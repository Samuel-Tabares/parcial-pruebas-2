import random

from locust import HttpUser, between, events, task


P95_OBJETIVO_MS = 300
USUARIOS_OBJETIVO = 30


class UsuarioRecarga(HttpUser):
    wait_time = between(0.1, 0.5)

    @task(3)
    def recarga_normal(self):
        monto = random.choice([1000, 5000, 9999, 10000, 20000, 29999])
        self.client.post(
            "/recargas",
            json={"monto": monto, "es_premium": False},
            name="POST /recargas",
        )

    @task(2)
    def recarga_premium(self):
        monto = random.choice([10000, 20000, 30000, 40000, 50000])
        self.client.post(
            "/recargas",
            json={"monto": monto, "es_premium": True},
            name="POST /recargas",
        )

    @task(1)
    def health(self):
        self.client.get("/health", name="GET /health")


@events.quitting.add_listener
def verificar_p95(environment, **_):
    stats = environment.stats.total
    p95 = stats.get_response_time_percentile(0.95)
    print(f"P95 medido: {p95} ms (objetivo < {P95_OBJETIVO_MS} ms)")
    if stats.num_failures > 0:
        print(f"Hubo {stats.num_failures} fallos en las solicitudes")
        environment.process_exit_code = 1
        return
    if p95 is None or p95 >= P95_OBJETIVO_MS:
        print("El P95 NO cumple el objetivo")
        environment.process_exit_code = 2
    else:
        print("El P95 cumple el objetivo")
        environment.process_exit_code = 0
