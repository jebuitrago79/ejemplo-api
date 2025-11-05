from typing import Optional

from pydantic import BaseModel, Field

class Admi (BaseModel):
    id : int
    name : str
    email : str

class Vendedor (BaseModel):
    id : int
    name : str
    email : str
    Tienda : str

class Cliente (BaseModel):
    id : int
    name : str
    email : str
    Compras : str