from src.database.repositorio import CarritoRepositorio
from src.database.models import CarritoDB


def test_agregar_item_persiste_en_base_de_datos(db_session):
    repo = CarritoRepositorio(db_session)

    item = repo.agregar_item(
        sesion_id="sesion-test-001",
        nombre="Teclado Mecanico",
        precio=250000.0,
        cantidad=2
    )

    assert item.id is not None
    assert item.nombre == "Teclado Mecanico"
    assert item.precio == 250000.0
    assert item.cantidad == 2

    carrito_db = db_session.query(CarritoDB).filter(
        CarritoDB.sesion_id == "sesion-test-001"
    ).first()

    assert carrito_db is not None
    assert len(carrito_db.items) == 1
    assert carrito_db.items[0].nombre == "Teclado Mecanico"


def test_calcular_total_con_multiples_items(db_session):
    repo = CarritoRepositorio(db_session)

    repo.agregar_item("sesion-test-002", "Mouse", 50000.0, 1)
    repo.agregar_item("sesion-test-002", "Monitor", 800000.0, 1)

    total = repo.calcular_total("sesion-test-002")

    assert total == 850000.0