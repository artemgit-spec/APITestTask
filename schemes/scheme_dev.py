from pydantic import BaseModel


class CreateDev(BaseModel):
    name: str
    version: float
    status: bool = False


class InfoDev(BaseModel):
    name: str
    version: float
    status: bool = False
