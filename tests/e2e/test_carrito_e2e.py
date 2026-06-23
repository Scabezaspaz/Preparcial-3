from playwright.sync_api import sync_playwright, expect


def test_agregar_producto_y_validar_total_en_frontend():
    """
    Flujo E2E de frontend:
    1. Navega a /carrito
    2. Llena el formulario con Nombre, Precio y Cantidad
    3. Hace clic en agregar
    4. Valida que el total-carrito muestre el valor correcto
    """
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("http://localhost:4200/carrito")

        page.get_by_test_id("input-nombre-producto").fill("Monitor")
        page.get_by_test_id("input-precio-producto").fill("1500000")
        page.get_by_test_id("input-cantidad-producto").fill("1")

        page.get_by_test_id("btn-agregar-producto").click()

        total = page.get_by_test_id("total-carrito")
        expect(total).to_contain_text("1.500.000")

        browser.close()