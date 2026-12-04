from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_products_json


def test_cart(driver):
    try:
        logger.info("Inicializando prueba de carrito")
        login_page = LoginPage(driver)
        
        inventory_page = InventoryPage(driver)

        cart_page = CartPage(driver)

        logger.info("Ingresando a la pagina web del carrito")
        driver.get("https://www.saucedemo.com/")

        logger.info("Ingresando credenciales para inicio de sesion")
        login_page.login("standard_user","secret_sauce")
        logger.info("sesion iniciada exitosamente")

        logger.info("Ingresando a la pagina de inventario")

        logger.info("leyendo 1er producto de json")
        producto= read_products_json()[0]

        logger.info("agregando producto del json al carrito")
        inventory_page.agregar_al_carrito(producto["nombre"])
        
        assert inventory_page.get_contador_carrito() == "1"
        logger.info("Prueba de contador de carrito validada")

        logger.info("Redirigiendo a la pagina del carrito")
        inventory_page.ir_al_carrito()
        
        assert cart_page.get_nombre_producto() == producto["nombre"]
        logger.info("Prueba nombre producto en carrito contra JSON validada")
        
        assert cart_page.get_precio_producto() == producto["precio"]
        logger.info("Prueba precio producto en carrito contra JSON validada")

    except Exception:
        logger.exception("Error durante la prueba de carrito")
        raise