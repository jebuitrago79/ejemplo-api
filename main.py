from typing import List, Union
from fastapi import FastAPI
from Models import Admi, Vendedor, Cliente

app = FastAPI()

admins_db: List[Admi] = []
vendedores_db: List[Vendedor] = []
clientes_db: List[Cliente] = []


@app.get("/")
def read_root():
    return {"message": "API de ejemplo con Admi, Vendedor y Cliente"}


@app.get("/admins", response_model=List[Admi])
def get_admins():
    return admins_db

@app.post("/admins", response_model=Admi)
def create_admin(admin: Admi):
    admins_db.append(admin)
    return admin

@app.get("/vendedores", response_model=List[Vendedor])
def get_vendedores():
    return vendedores_db

@app.post("/vendedores", response_model=Vendedor)
def create_vendedor(vendedor: Vendedor):
    vendedores_db.append(vendedor)
    return vendedor


@app.get("/clientes", response_model=List[Cliente])
def get_clientes():
    return clientes_db

@app.post("/clientes", response_model=Cliente)
def create_cliente(cliente: Cliente):
    clientes_db.append(cliente)
    return cliente



