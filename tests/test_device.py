import pytest


@pytest.mark.parametrize(
    "data, status, answer",
    [
        (
            {"name": "string", "version": 0, "status": False},
            201,
            {"detail": "Устройство добавлено"},
        )
    ],
)
def test_create(data, status, answer, client):
    resp = client.post("/devices/create-device", json=data)
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "id, status, answer",
    [
        (
            2,
            200,
            [
                {
                    "name": "battery6",
                    "rated_voltage": 24,
                    "residual_capacity": 133.4,
                    "service_life": 4,
                }
            ],
        ),
        (3, 200, {"detail": "Нед подключенных аккумуляторов"}),
    ],
)
def test_connect_battery(id, status, answer, client):
    resp = client.get(f"/devices/connect-battery/{id}")
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "id, data, status, answer",
    [
        (
            1,
            {"name": "string", "version": 0, "status": False},
            200,
            {
                "detail": "Изменения не были внесены",
            },
        ),
        (
            1,
            {"name": "new_name", "version": 0, "status": False},
            200,
            {"detail": "Изменения были внесены"},
        ),
        (
            1,
            {"name": "string", "version": 0.1, "status": False},
            200,
            {"detail": "Изменения были внесены"},
        ),
        (
            1,
            {"name": "string", "version": 0, "status": True},
            200,
            {"detail": "Изменения были внесены"},
        ),
        (
            5,
            {"name": "string", "version": 0, "status": False},
            404,
            {
                "detail": "Нет такого устройства",
            },
        ),
    ],
)
def test_update(id, data, status, answer, client):
    resp = client.patch(f"/devices/update-info/{id}", json=data)
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "id, status, answer",
    [
        (3, 200, {"detail": "Устройство удалено"}),
        (8, 404, {"detail": "Нет такого устройства"}),
    ],
)
def test_delete(id, status, answer, client):
    resp = client.delete(f"/devices/delete-dev/{id}")
    assert resp.status_code == status
    assert resp.json() == answer
