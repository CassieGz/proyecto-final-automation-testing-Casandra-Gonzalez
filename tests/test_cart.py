from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_cart(driver):

    login_page = LoginPage(driver)
    
    inventory_page = InventoryPage(driver)

    cart_page = CartPage(driver)
    
    driver.get("https://www.saucedemo.com/")
    
    login_page.login("standard_user","secret_sauce")
    
    inventory_page.agregar_al_carrito()
    inventory_page.ir_al_carrito()

    assert "cart.html" in driver.current_url
    assert cart_page.get_nombre_producto() != ""

    