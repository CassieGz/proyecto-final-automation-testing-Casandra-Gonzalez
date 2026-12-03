from selenium.webdriver.common.by import By  #trae selectores,etc
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def get_productos(self):
        return self.driver.find_elements(By.CLASS_NAME,"inventory_item")

    def get_nombre_primer_producto(self):
        producto = self.get_productos()

        return producto[0].find_element(By.CLASS_NAME,"inventory_item_name").text
    
    def get_precio_primer_producto(self):
        producto = self.get_productos()

        return producto[0].find_element(By.CLASS_NAME,"inventory_item_price").text

    def menu_visible(self):
        menu = self.driver.find_element(By.ID, "react-burger-menu-btn")
        return menu.is_displayed()
    
    def filtro_visible(self):
            filtro = self.driver.find_element(By.CLASS_NAME, "product_sort_container")
            return filtro.is_displayed()

    # relacionados con el carrito
    def agregar_al_carrito(self,nombre):
        productos = self.get_productos()
        for producto in productos:
            nombre_producto = producto.find_element(By.CLASS_NAME,"inventory_item_name").text
            if nombre_producto == nombre:
                print(nombre_producto)
                producto.find_element(By.TAG_NAME,"button").click()
                return
            
        raise AssertionError(f"No se encontró el producto: {nombre}")
    

    def ir_al_carrito(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    def get_contador_carrito(self):
        return self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text