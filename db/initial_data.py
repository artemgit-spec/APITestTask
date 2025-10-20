from db.db_manag import SessionLocal
from db.models import BatteryModel, DeviceModel


def data_db():
    db = SessionLocal()
    if not db.query(DeviceModel).first():
        device1 = DeviceModel(name="device1", version=0.1, status=True)
        device2 = DeviceModel(name="device2", version=0.1, status=True)

        battery1 = BatteryModel(
            name="battery1",
            rated_voltage=24,
            residual_capacity=133.4,
            service_life=4,
        )
        battery2 = BatteryModel(
            name="battery2",
            rated_voltage=24,
            residual_capacity=133.4,
            service_life=4,
        )
        battery3 = BatteryModel(
            name="battery3",
            rated_voltage=24,
            residual_capacity=133.4,
            service_life=4,
        )
        battery4 = BatteryModel(
            name="battery4",
            rated_voltage=24,
            residual_capacity=133.4,
            service_life=4,
        )
        battery5 = BatteryModel(
            name="battery5",
            rated_voltage=24,
            residual_capacity=133.4,
            service_life=4,
        )
        db.add_all([device1, device2, battery1, battery2, battery3, battery4, battery5])
        db.commit()
        db.close()
