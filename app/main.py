from fastapi import FastAPI
from app.core.database import db
from app.routes.usuario_routes import router as usuario_router
from app.routes.conta_routes import router as conta_router

app = FastAPI()

@app.on_event("startup")
def startup():
    if db.is_closed():
        db.connect()

@app.on_event("shutdown")
def shutdown():
    if not db.is_closed():
        db.close()

app.include_router(usuario_router)

app.include_router(conta_router)