Feature: Login en SauceDemo
Como usuario registrado
Quiero poder iniciar sesión
Para acceder al inventario de productos (US)

    Background:
        #scenario que se repite
        Given el usuario esta en la pagina de login

    Scenario: Inicio de sesion exitoso con credenciales validas
        When ingresa en inputs "standard_user" y "secret_sauce"
        And hace click en el boton login
        Then deberia ver la pagina de inventario

    Scenario: Inicio de sesion con contrasenia invalida
        When ingresa en inputs "standard_user" y "1234"
        And hace click en el boton login
        Then deberia mostrarse un mensaje de error "Epic sadface: Username and password do not match any user in this service"


    # scenario de multiples datos parametrizados en formato tabla --tengo que usar outline
    Scenario Outline: login invalido con diferentes credenciales
        When ingresa en inputs "<usuario>" y "<password>"
        And hace click en el boton login
        Then deberia mostrarse un mensaje de error "<message>"

    Examples:
        |usuario|password|message|
        |standard_user|1234|Epic sadface: Username and password do not match any user in this service|
        |standart_user|secret_sauce|Epic sadface: Username and password do not match any user in this service|
        |vacio|secret_sauce|Epic sadface: Username is required|   
        |standard_user|vacio|Epic sadface: Password is required|
