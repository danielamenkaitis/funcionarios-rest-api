from fastapi import FastAPI
from app.routes.funcionario_routes import router as funcionario_router

app = FastAPI()
app.include_router(funcionario_router, prefix="/func/v1", tags=["Funcionários"])
