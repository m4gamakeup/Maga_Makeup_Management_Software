"""Create the FastAPI app. Every route lives under /api (see docs/arquitectura.md)."""

from fastapi import APIRouter, FastAPI

from backend import __version__
from backend.routers import (
    auth,
    cartera,
    clientes,
    compras,
    demo,
    despacho,
    envios,
    health,
    inicio,
    pedidos,
    productos,
    proveedores,
)
from backend.routers.errores import registrar_manejadores
from backend.whatsapp import webhook

app = FastAPI(
    title="Maga Make Up API",
    version=__version__,
    docs_url="/api/docs",
    redoc_url=None,
    openapi_url="/api/openapi.json",
)
registrar_manejadores(app)

api = APIRouter(prefix="/api")
api.include_router(health.router)
api.include_router(auth.router)
api.include_router(clientes.router)
api.include_router(productos.router)
api.include_router(proveedores.router)
api.include_router(pedidos.router)
api.include_router(despacho.router)
api.include_router(cartera.router)
api.include_router(compras.router)
api.include_router(inicio.router)
api.include_router(demo.router)
api.include_router(envios.router)
api.include_router(webhook.router)

app.include_router(api)
