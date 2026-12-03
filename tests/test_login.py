import pytest

from pages.login_page import LoginPage
from utils.reader import read_users_csv


#creo la parametrizacion
@pytest.mark.parametrize(
            "data",
            read_users_csv()
    )          
#paso los parametros tal como los escribi en los marcadores
def test_login(driver,data):

    #abre naveg
    login_page = LoginPage(driver)
    #ingresa a la pag
    driver.get("https://www.saucedemo.com/")

    login_page.login(data["usuario"],data["password"])

    if data["tipo_usuario"] == "true":
        print(data["tipo_usuario"])
        #validación
        assert "/inventory.html" in driver.current_url
    elif data["tipo_usuario"] == "false":
        error=login_page.get_mensaje_error()
        print(error)
        assert "Epic sadface" in error

  