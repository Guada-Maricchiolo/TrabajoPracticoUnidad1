from pydantic import BaseModel, EmailStr


class ClienteBase(BaseModel):
    nombre: str
    email: EmailStr  # valida formato email


class ClienteCreate(ClienteBase):
    pass


class ClienteRead(ClienteBase):
    id: int