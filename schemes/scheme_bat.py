from pydantic import BaseModel, ConfigDict


class CreateBat(BaseModel):
    name: str
    rated_voltage: int
    residual_capacity: float
    service_life: int


class Connect(BaseModel):
    id_device: int
    id_battery: int
