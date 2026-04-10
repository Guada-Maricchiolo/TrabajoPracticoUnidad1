from fastapi import APIRouter, status
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])


# Crear cliente
@router.post(
    "/",
    response_model=schemas.ClienteRead,
    status_code=status.HTTP_201_CREATED
)
def crear_cliente(cliente: schemas.ClienteCreate):
    return services.crear(cliente)


# Listar clientes con query param
@router.get("/", response_model=list[schemas.ClienteRead])
def listar_clientes(limit: int = 10):
    return services.listar()[:limit]


# Obtener por ID
@router.get("/{cliente_id}", response_model=schemas.ClienteRead)
def obtener_cliente(cliente_id: int):
    return services.obtener_por_id(cliente_id)


# Eliminar cliente
@router.delete("/{cliente_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_cliente(cliente_id: int):
    services.eliminar(cliente_id)


# Actualizar cliente
@router.put("/{cliente_id}", response_model=schemas.ClienteRead)
def actualizar_cliente(cliente_id: int, cliente: schemas.ClienteCreate):
    return services.actualizar(cliente_id, cliente)