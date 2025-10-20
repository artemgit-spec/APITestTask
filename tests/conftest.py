import pytest
from fastapi.testclient import TestClient

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from main import app
from db.db_manag import get_db
from db.models import Base, BatteryModel, DeviceModel

test_base = "sqlite:///test.db"


@pytest.fixture(scope="function")
def test_db():
    engine = create_engine(test_base, connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_session(test_db):
    test_session = sessionmaker(bind=test_db)
    session = test_session()
    for table in reversed(Base.metadata.sorted_tables):
        session.execute(table.delete())
    session.commit()

    device1 = DeviceModel(name="device1", version=0.1, status=True)
    device2 = DeviceModel(name="device2", version=0.1, status=True)
    device3 = DeviceModel(name="device3", version=0.1, status=True)

    battery1 = BatteryModel(
        name="battery1",
        rated_voltage=24,
        residual_capacity=133.4,
        service_life=4,
        device_id=1,
    )
    battery2 = BatteryModel(
        name="battery2",
        rated_voltage=24,
        residual_capacity=133.4,
        service_life=4,
        device_id=1,
    )
    battery3 = BatteryModel(
        name="battery3",
        rated_voltage=24,
        residual_capacity=133.4,
        service_life=4,
        device_id=1,
    )
    battery4 = BatteryModel(
        name="battery4",
        rated_voltage=24,
        residual_capacity=133.4,
        service_life=4,
        device_id=1,
    )
    battery5 = BatteryModel(
        name="battery5",
        rated_voltage=24,
        residual_capacity=133.4,
        service_life=4,
    )
    battery6 = BatteryModel(
        name="battery6",
        rated_voltage=24,
        residual_capacity=133.4,
        service_life=4,
        device_id=2,
    )
    session.add_all(
        [
            device1,
            device2,
            device3,
            battery1,
            battery2,
            battery3,
            battery4,
            battery5,
            battery6,
        ]
    )
    session.commit()
    yield session
    session.rollback()
    session.close()


@pytest.fixture
def client(test_session):
    def override_get_db():
        try:
            yield test_session
        finally:
            test_session.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app)
