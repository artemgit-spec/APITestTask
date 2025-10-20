from fastapi import APIRouter, Depends, status, HTTPException
from typing import Annotated

from sqlalchemy import select, insert
from sqlalchemy.orm import Session

from db.db_manag import get_db
from db.models import BatteryModel, DeviceModel

from schemes.scheme_bat import CreateBat, Connect


router_b = APIRouter(prefix="/batteries", tags=["Управление АКБ"])


@router_b.post("/create-bat", status_code=status.HTTP_201_CREATED)
async def create_battery(
    db: Annotated[Session, Depends(get_db)], create_bat: CreateBat
):
    db.execute(
        insert(BatteryModel).values(
            name=create_bat.name,
            rated_voltage=create_bat.rated_voltage,
            residual_capacity=create_bat.residual_capacity,
            service_life=create_bat.residual_capacity,
        )
    )
    db.commit()
    return {"detail": "Аккумулятор добавлен"}


@router_b.get("/all-batteries")
async def all_batteries(db: Annotated[Session, Depends(get_db)]):
    batteries = db.scalars(
        select(BatteryModel).where(BatteryModel.is_delete == False)
    ).all()
    return batteries


@router_b.patch("/connect")
async def connecting_battery(db: Annotated[Session, Depends(get_db)], con: Connect):
    device = db.scalar(select(DeviceModel).where(DeviceModel.id == con.id_device))
    battery = db.scalar(select(BatteryModel).where(BatteryModel.id == con.id_battery))

    # добавить проверку на колличество аккумуляторов. Если больше пяти, то нельзя подключать
    if not device and not battery:
        answer = {
            "detail": "Устройство и аккумулятор не найдены",
        }
    elif not device:
        answer = {"detail": "Устройство не найдено"}
    elif not battery:
        answer = {"detail": "Аккумулятор не найден"}
    else:
        device_batteries = db.scalars(
            select(BatteryModel).where(BatteryModel.device_id == con.id_device)
        ).all()
        if len(device_batteries) >= 5:
            answer = {
                "detail": "Подключено пять аккумуляторов",
            }
        else:
            list_id = [i.id for i in device_batteries]
            if con.id_battery not in list_id:
                battery.device_id = con.id_device
                db.commit()
                answer = {
                    "detail": "Аккумулятор присоединен",
                }
            else:
                answer = {
                    "detail": "Аккумулятор уже подключен",
                }
    return answer


@router_b.patch("/disconnect")
async def disconnect_battery(db: Annotated[Session, Depends(get_db)], con: Connect):
    device = db.scalar(select(DeviceModel).where(DeviceModel.id == con.id_device))
    battery = db.scalar(select(BatteryModel).where(BatteryModel.id == con.id_battery))
    if not device and not battery:
        answer = {
            "detail": "Устройство и аккумулятор не найдены",
        }
    elif not device:
        answer = {"detail": "Устройство не найдено"}
    elif not battery:
        answer = {"detail": "Аккумулятор не найден"}
    else:
        device_batteries = db.scalars(
            select(BatteryModel).where(BatteryModel.device_id == con.id_device)
        ).all()
        list_id = [i.id for i in device_batteries]
        if con.id_battery in list_id:
            battery.device_id = None
            db.commit()
            answer = {
                "detail": "Аккумулятор отсоединен",
            }
        else:
            answer = {
                "detail": "Аккумулятор не был подключен",
            }
    return answer


@router_b.patch("/update-info/{id}")
async def update_info(
    db: Annotated[Session, Depends(get_db)],
    id: int,
    new_info: CreateBat,
):
    battery = db.scalar(select(BatteryModel).where(BatteryModel.id == id))
    if not battery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Нет такого устройства"
        )
    if (
        new_info.name == "string"
        and new_info.rated_voltage == 0
        and new_info.residual_capacity == 0.0
        and new_info.service_life == 0
    ):
        return {
            "detail": "Изменения не были внесены",
        }
    elif new_info.name != "string":
        battery.name = new_info.name
    elif new_info.rated_voltage != 0:
        battery.rated_voltage == new_info.rated_voltage
    elif new_info.residual_capacity != 0.0:
        battery.residual_capacity = new_info.residual_capacity
    elif new_info.service_life != 0:
        battery.service_life = new_info.service_life
    db.commit()
    return {"detail": "Изменения были внесены"}


@router_b.delete("/delete-bat/{id}")
async def delete_dev(db: Annotated[Session, Depends(get_db)], id: int):
    battery = db.scalar(select(BatteryModel).where(BatteryModel.id == id))
    if not battery:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Нет такого устройства"
        )
    battery.is_delete = True
    return {"detail": "Устройство удалено"}
