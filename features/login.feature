Feature: Login en SauceDemo
Como usuario registrado
Quiero poder iniciar sesión
Para acceder al inventario de productos (US)
    Scenario: Inicio de sesion exitoso con credenciales validas
        Given el usuario esta en la pagina de login
        When ingresa en inputs "standard_user" y "secret_sauce"
        And hace click en el boton login
        Then deberia ver la pagina de inventario