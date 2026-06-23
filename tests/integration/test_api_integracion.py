def test_post_agregar_producto_persiste_en_postgresql(client, db_session):
    response = client.post(
        "/carrito/sesion-api-001/productos",
        json={"nombre": "Laptop", "precio": 3500000.0, "cantidad": 1}
    )

    assert response.status_code == 201
    data = response.json()
    assert data["mensaje"] == "Producto agregado"
    assert "item_id" in data

    from src.database.models import CarritoDB
    carrito = db_session.query(CarritoDB).filter(
        CarritoDB.sesion_id == "sesion-api-001"
    ).first()

    assert carrito is not None
    assert len(carrito.items) == 1
    assert carrito.items[0].nombre == "Laptop"


def test_get_carrito_devuelve_total_correcto(client):
    client.post(
        "/carrito/sesion-api-002/productos",
        json={"nombre": "Audifonos", "precio": 150000.0, "cantidad": 2}
    )

    response = client.get("/carrito/sesion-api-002")

    assert response.status_code == 200
    data = response.json()
    assert data["sesion_id"] == "sesion-api-002"
    assert data["total"] == 300000.0