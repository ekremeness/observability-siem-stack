import time
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Monitored DevOps API")
Instrumentator().instrument(app).expose(app)


@app.get("/")
def home():
    return {"status": "ok", "service": "observability-api"}


@app.get("/yavas")
def slow():
    time.sleep(1.5)
    return {"status": "slow_response", "delay": "1.5s"}


@app.get("/hata")
def error():
    raise HTTPException(status_code=500, detail="Simule edilmis sunucu hatasi!")


@app.get("/admin")
def admin():
    raise HTTPException(status_code=401, detail="Yetkisiz erisim denemesi!")