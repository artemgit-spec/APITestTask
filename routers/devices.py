from fastapi import APIRouter, Depends, status, HTTPException
from typing import Annotated

from sqlalchemy import select, insert
from sqlalchemy.orm import Session

from db.db_manag import get_db
from db.models import DeviceModel, BatteryModel

from schemes.scheme_dev import CreateDev, InfoDev


router_d = APIRouter(prefix="/devices", tags=["Управления устройствами"])


@router_d.post("/create-device", status_code=status.HTTP_201_CREATED)
async def create_dev(db: Annotated[Session, Depends(get_db)], new_dev: CreateDev):
    db.execute(
        insert(DeviceModel).values(
            name=new_dev.name, version=new_dev.version, status=new_dev.status
        )
    )
    db.commit()
    return {"detail": "Устройство добавлено"}


@router_d.get("/all-device", response_model=list[InfoDev])
async def all_device(db: Annotated[Session, Depends(get_db)]):
    devices = db.scalars(
        select(DeviceModel).where(DeviceModel.is_delete == False)
    ).all()
    return devices


@router_d.get("/connect-battery/{id}")
async def connect(db: Annotated[Session, Depends(get_db)], id: int):
    con_batteries = db.scalars(
        select(BatteryModel).where(BatteryModel.device_id == id)
    ).all()
    if not con_batteries:
        result = {"detail": "Нед подключенных аккумуляторов"}
    else:
        result = [
            BatteryModel(
                name=b.name,
                rated_voltage=b.rated_voltage,
                residual_capacity=b.residual_capacity,
                service_life=b.service_life,
            )
            for b in con_batteries
        ]
    return result


@router_d.patch("/update-info/{id}")
async def update_info(
    db: Annotated[Session, Depends(get_db)],
    id: int,
    new_info: InfoDev,
):
    device = db.scalar(select(DeviceModel).where(DeviceModel.id == id))
    if not device:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Нет такого устройства"
        )
    if (
        new_info.name == "string"
        and new_info.version == 0.0
        and new_info.status == False
    ):
        return {
            "detail": "Изменения не были внесены",
        }
    elif new_info.name != "string":
        device.name = new_info.name
    elif new_info.version != 0.0:
        device.version = new_info.version
    elif new_info.status != False:
        device.status = new_info.status
    db.commit()
    return {"detail": "Изменения были внесены"}


@router_d.delete("/delete-dev/{id}")
async def delete_dev(db: Annotated[Session, Depends(get_db)], id: int):
    device = db.scalar(select(DeviceModel).where(DeviceModel.id == id))
    if not device:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Нет такого устройства"
        )
    device.is_delete = True
    return {"detail": "Устройство удалено"}
