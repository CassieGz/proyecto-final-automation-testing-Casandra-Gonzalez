from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_inventory(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    driver.get("https://www.saucedemo.com/")

    login_page.login("standard_user","secret_sauce")

    productos = inventory_page.get_productos()

    assert len(productos) > 0

    assert inventory_page.get_nombre_primer_producto() == "Sauce Labs Backpack"

    assert inventory_page.get_precio_primer_producto() == "$29.99"

    assert inventory_page.menu_visible()

    assert inventory_page.filtro_visible()