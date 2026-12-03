from pages.login_page import LoginPage


def test_login_exitoso(driver):

    #abre naveg
    login_page = LoginPage(driver)
    #ingresa a la pag
    driver.get("https://www.saucedemo.com/")

    login_page.login("standard_user","secret_sauce")

    #validación
    assert "/inventory.html" in driver.current_url

  