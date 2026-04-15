from fastapi import FastAPI
from routes import router

app = FastAPI(title="API de Jogos")

app.include_router(router)