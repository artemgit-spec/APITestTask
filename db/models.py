from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from db.db_manag import Base


class DeviceModel(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    version = Column(Float)
    status = Column(Boolean, default=False)
    is_delete = Column(Boolean, default=False)
    batteries = relationship("BatteryModel", back_populates="device")


class BatteryModel(Base):
    __tablename__ = "batteries"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    rated_voltage = Column(Integer, nullable=False)  # номинальное напряжение
    residual_capacity = Column(Float, nullable=False)  # остаточная емкость
    service_life = Column(Integer, nullable=False)  # срок службы
    is_delete = Column(Boolean, default=False)
    device_id = Column(Integer, ForeignKey("devices.id"), default=None)
    device = relationship("DeviceModel", back_populates="batteries")
