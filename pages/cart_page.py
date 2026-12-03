from selenium.webdriver.common.by import By  #trae selectores,etc
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    
    def __init__(self, driver):
        
        self.driver = driver
        self.wait = WebDriverWait(driver,10)    
        
    def get_nombre_producto(self):    
        return self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_name"))).text
    
    def get_precio_producto(self):
        precio = self.wait.until(EC.visibility_of_element_located((By.CLASS_NAME,"inventory_item_price"))).text
        return float(precio.replace("$",""))