import httpx
import pytest


BASE_URL = "http://localhost:8000"


def test_flujo_completo_agregar_productos_y_validar_total():
    """
    Escenario E2E a nivel de API:
    1. Agrega dos productos diferentes a un carrito.
    2. Consulta el estado del carrito.
    3. Valida que el total corresponde a la suma matematica esperada.
    """
    sesion_id = "sesion-sistema-e2e-001"

    producto_1 = {"nombre": "Teclado", "precio": 120000.0, "cantidad": 1}
    producto_2 = {"nombre": "Mouse", "precio": 80000.0, "cantidad": 2}

    with httpx.Client(base_url=BASE_URL) as cliente:
        respuesta_1 = cliente.post(
            f"/carrito/{sesion_id}/productos",
            json=producto_1
        )
        assert respuesta_1.status_code == 201

        respuesta_2 = cliente.post(
            f"/carrito/{sesion_id}/productos",
            json=producto_2
        )
        assert respuesta_2.status_code == 201

        respuesta_carrito = cliente.get(f"/carrito/{sesion_id}")
        assert respuesta_carrito.status_code == 200

        data = respuesta_carrito.json()
        total_esperado = (producto_1["precio"] * producto_1["cantidad"]) + \
                          (producto_2["precio"] * producto_2["cantidad"])

        assert data["total"] == total_esperado
        assert data["sesion_id"] == sesion_id