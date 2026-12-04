from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


def test_inventory(driver):
    try:
        logger.info("Inicializando prueba de inventario")
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)

        logger.info("Ingresando a la pagina web")
        driver.get("https://www.saucedemo.com/")

        logger.info("Ingresando credenciales para inicio de sesion")
        login_page.login("standard_user","secret_sauce")
        logger.info("sesion iniciada exitosamente")

        productos = inventory_page.get_productos()
        logger.info("Productos de la pagina web obtenidos")

        assert len(productos) > 0
        logger.info("Prueba de cantidad de productos validada")

        assert inventory_page.get_nombre_primer_producto() == "Sauce Labs Backpack"
        assert inventory_page.get_precio_primer_producto() == "$29.99"
        logger.info("Prueba de integridad de informacion del primer producto validada")

        assert inventory_page.menu_visible()
        logger.info("Prueba menu visible de la pagina validada")
        
        assert inventory_page.filtro_visible()
        logger.info("Prueba de visibilidad del filtro validada")

    except Exception:
        logger.exception("Error durante la prueba de inventario")
        raise    