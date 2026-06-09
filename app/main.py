from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes.pages import router as pages_router
from app.routes.recommendations import router as recommendations_router


app = FastAPI(
    title="Especialista em Hardware",
    description="Sistema especialista para recomendacao de hardware baseado no perfil do usuario.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(pages_router)
app.include_router(recommendations_router, prefix="/api")
