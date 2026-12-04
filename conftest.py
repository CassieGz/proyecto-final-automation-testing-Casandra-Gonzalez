#fixtures globales para todas las pruebas --fixture permite incorporar una f en otras pruebas llamandola

import os

import pytest
import requests
from selenium import webdriver

#Inicializar el driver con Chrome, el implicity wait y el quit

@pytest.fixture
#inicializar el navegador
def driver():
    #setup
    driver = webdriver.Chrome()

    driver.implicitly_wait(10)

    #yield- pausa-puente-nudo --es lo q esta dentro del try de las pruebas
    yield driver

    #teardown
    driver.quit()
    
    
API_KEY = os.getenv("REQRES_API_KEY")    

def get_api_headers():
    if not API_KEY:
        raise ValueError("Falta configurar la variable de entorno REQRES_API_KEY")
    return {
        "x-api-key": API_KEY,
        "Content-Type": "application/json",
    }
