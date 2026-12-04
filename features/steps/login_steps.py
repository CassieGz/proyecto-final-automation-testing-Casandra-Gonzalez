#pasos del login.feature codeados
from behave import given, then, when

from pages.login_page import LoginPage


@given("el usuario esta en la pagina de login")

def step_usuario_en_login(context):
    #creo parametro context(parametro que se comparte entre given when then)--aca driver
    #defino el constructor para traer f del objeto LP
    context.login_page = LoginPage(context.driver)
    context.login_page.abrir_pagina()

@when('ingresa en inputs "{standard_user}" y "{secret_sauce}"')

def step_ingresar_credenciales(context,standard_user,secret_sauce):
    context.login_page.ingresar_usuario(standard_user)
    context.login_page.ingresar_password(secret_sauce)

#se pone when porque es un and que extiende el when
@when("hace click en el boton login")
def step_ckick_login(context):
    context.login_page.hacer_click_login()

@then("deberia ver la pagina de inventario") 
def step_validar_login_exitoso(context):
    assert "/inventory.html" in context.driver.current_url