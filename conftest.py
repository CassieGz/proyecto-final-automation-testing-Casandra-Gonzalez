#fixtures globales para todas las pruebas --fixture permite incorporar una f en otras pruebas llamandola

import os

import pytest
import requests
from dotenv import load_dotenv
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
    
# Carga variables desde .env si el archivo existe; si no existe, no falla y usa las de la terminal

load_dotenv()    

def get_api_headers():
    api_key = os.getenv("REQRES_API_KEY")
    if not api_key:
        raise ValueError(
            "Falta configurar la variable de entorno REQRES_API_KEY. Leer el README.md"
        )
    return {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }
