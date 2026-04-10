from typing import List
from fastapi import HTTPException
from .schemas import ClienteCreate, ClienteRead

db_clientes: List[ClienteRead] = []
id_counter = 1


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def listar():
    return db_clientes


def obtener_por_id(cliente_id: int) -> ClienteRead:
    for cliente in db_clientes:
        if cliente.id == cliente_id:
            return cliente
    raise HTTPException(status_code=404, detail="Cliente no encontrado")


def eliminar(cliente_id: int):
    for i, cliente in enumerate(db_clientes):
        if cliente.id == cliente_id:
            return db_clientes.pop(i)
    raise HTTPException(status_code=404, detail="Cliente no encontrado")


def actualizar(cliente_id: int, data: ClienteCreate) -> ClienteRead:
    for i, cliente in enumerate(db_clientes):
        if cliente.id == cliente_id:
            actualizado = ClienteRead(id=cliente_id, **data.model_dump())
            db_clientes[i] = actualizado
            return actualizado
    raise HTTPException(status_code=404, detail="Cliente no encontrado")