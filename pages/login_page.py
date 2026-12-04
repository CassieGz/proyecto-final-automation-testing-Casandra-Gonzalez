#POM encapsula la estructura de la UI(selectores/locators) y el comportamiento separando de la logica de pruebas
from selenium.webdriver.common.by import By  #trae selectores,etc
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    #se definen todos los datos y variables con los q vamos a inicializar un objeto  --constructor
    def __init__(self, driver):
        self.driver = driver  #self funciona como un this.
        self.wait = WebDriverWait(driver,10)

    def abrir_pagina(self):
        self.driver.get("https://www.saucedemo.com/")    

    def ingresar_usuario(self, usuario="standard_user"):
        self.wait.until(EC.presence_of_element_located((By.ID,"user-name"))).send_keys(usuario)
        #self.driver.find_element(By.ID,"user-name").send_keys(usuario)

    def ingresar_password(self, password):
        self.driver.find_element(By.ID,"password").send_keys(password)

    def hacer_click_login(self):
        self.driver.find_element(By.ID,"login-button").click()
        
    def get_mensaje_error(self):
        texto_error = self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR,".error > h3")))
        return texto_error.text             

    def login(self,usuario,password):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()