from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.reader import read_products_json


def test_cart(driver):

    login_page = LoginPage(driver)
    
    inventory_page = InventoryPage(driver)

    cart_page = CartPage(driver)
    
    driver.get("https://www.saucedemo.com/")
    
    login_page.login("standard_user","secret_sauce")
    
    #leer 1er prod de json
    producto= read_products_json()[0]

    #agregar producto del json
    inventory_page.agregar_al_carrito(producto["nombre"])
    
    assert inventory_page.get_contador_carrito() == "1"

    # Ir al carrito
    inventory_page.ir_al_carrito()
    #validar nombre si coincide con el de json
    assert cart_page.get_nombre_producto() == producto["nombre"]
    #validar precio
    assert cart_page.get_precio_producto() == producto["precio"]

    