import pytest

from pages.login_page import LoginPage
from utils.logger import logger
from utils.reader import read_users_csv


#defino rerun individual
@pytest.mark.flaky(reruns=2,reruns_delay=5)
#creo la parametrizacion
@pytest.mark.parametrize(
            "data",
            read_users_csv()
    )          
#paso los parametros tal como los escribi en los marcadores
def test_login(driver,data):
    try:
        logger.info("Iniciando prueba de login")
        #abre naveg
        login_page = LoginPage(driver)
        #ingresa a la pag
        driver.get("https://www.saucedemo.com/")
        logger.info("Pagina abierta correctamente")

        login_page.login(data["usuario"],data["password"])
        logger.info("Ingreso de credenciales")

        if data["tipo_usuario"] == "true":
            print(data["tipo_usuario"])
            #validación
            assert "/inventory.html" in driver.current_url
            logger.info("Login exitoso")
        elif data["tipo_usuario"] == "false":
            error=login_page.get_mensaje_error()
            assert "Epic sadface" in error
            logger.info("Prueba de mensaje de error valida")

    except Exception:
        logger.exception("Error durante la prueba de login")
        raise        

  