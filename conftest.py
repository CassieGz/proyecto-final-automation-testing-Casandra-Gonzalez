#fixtures globales para todas las pruebas --fixture permite incorporar una f en otras pruebas llamandola

import pytest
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
