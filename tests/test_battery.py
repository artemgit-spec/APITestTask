import pytest


@pytest.mark.parametrize(
    "data, status, answer",
    [
        (
            {
                "name": "battery8",
                "rated_voltage": 24,
                "residual_capacity": 12.4,
                "service_life": 4,
            },
            201,
            {"detail": "Аккумулятор добавлен"},
        )
    ],
)
def test_create_battery(data, status, answer, client):
    resp = client.post("/batteries/create-bat", json=data)
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "data, status, answer",
    [
        (
            {"id_device": 1, "id_battery": 5},
            200,
            {
                "detail": "Аккумулятор присоединен",
            },
        ),
        (
            {"id_device": 4, "id_battery": 7},
            200,
            {
                "detail": "Устройство и аккумулятор не найдены",
            },
        ),
        (
            {"id_device": 1, "id_battery": 7},
            200,
            {
                "detail": "Аккумулятор не найден",
            },
        ),
        (
            {"id_device": 4, "id_battery": 2},
            200,
            {
                "detail": "Устройство не найдено",
            },
        ),
    ],
)
def test_connect(data, status, answer, client):
    resp = client.patch("/batteries/connect", json=data)
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "data, status, answer",
    [
        (
            {"id_device": 4, "id_battery": 7},
            200,
            {
                "detail": "Устройство и аккумулятор не найдены",
            },
        ),
        (
            {"id_device": 1, "id_battery": 7},
            200,
            {
                "detail": "Аккумулятор не найден",
            },
        ),
        (
            {"id_device": 6, "id_battery": 2},
            200,
            {
                "detail": "Устройство не найдено",
            },
        ),
        (
            {"id_device": 1, "id_battery": 1},
            200,
            {
                "detail": "Аккумулятор отсоединен",
            },
        ),
        (
            {"id_device": 1, "id_battery": 6},
            200,
            {
                "detail": "Аккумулятор не был подключен",
            },
        ),
    ],
)
def test_disconnect(data, status, answer, client):
    resp = client.patch("/batteries/disconnect", json=data)
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "id, data, status, answer",
    [
        (
            1,
            {
                "name": "string",
                "rated_voltage": 0,
                "residual_capacity": 0,
                "service_life": 0,
            },
            200,
            {
                "detail": "Изменения не были внесены",
            },
        ),
        (
            1,
            {
                "name": "string",
                "rated_voltage": 1,
                "residual_capacity": 1.3,
                "service_life": 4,
            },
            200,
            {
                "detail": "Изменения были внесены",
            },
        ),
        (
            1,
            {
                "name": "new battery",
                "rated_voltage": 0,
                "residual_capacity": 0,
                "service_life": 0,
            },
            200,
            {
                "detail": "Изменения были внесены",
            },
        ),
        (
            1,
            {
                "name": "string",
                "rated_voltage": 0,
                "residual_capacity": 1.4,
                "service_life": 0,
            },
            200,
            {
                "detail": "Изменения были внесены",
            },
        ),
        (
            1,
            {
                "name": "string",
                "rated_voltage": 0,
                "residual_capacity": 0,
                "service_life": 12,
            },
            200,
            {
                "detail": "Изменения были внесены",
            },
        ),
        (
            9,
            {
                "name": "string",
                "rated_voltage": 0,
                "residual_capacity": 0,
                "service_life": 12,
            },
            404,
            {
                "detail": "Нет такого устройства",
            },
        ),
    ],
)
def test_update(id, data, status, answer, client):
    resp = client.patch(f"/batteries/update-info/{id}", json=data)
    assert resp.status_code == status
    assert resp.json() == answer


@pytest.mark.parametrize(
    "id, status, answer",
    [
        (1, 200, {"detail": "Устройство удалено"}),
        (8, 404, {"detail": "Нет такого устройства"}),
    ],
)
def test_delete(id, status, answer, client):
    resp = client.delete(f"/batteries/delete-bat/{id}")
    assert resp.status_code == status
    assert resp.json() == answer
