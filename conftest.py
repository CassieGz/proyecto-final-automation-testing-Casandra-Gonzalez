#fixtures globales para todas las pruebas --fixture permite incorporar una f en otras pruebas llamandola

import base64  #codifica datos en binario utilizando cadena de caract
import os
import pathlib  #para trabajar con rutas de archivos

import pytest
import pytest_html
from dotenv import load_dotenv
from selenium import webdriver

#Inicializar el driver con Chrome, el implicity wait y el quit

@pytest.fixture
#inicializar el navegador
def driver():
    #setup
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    driver = webdriver.Chrome(options=options)

    driver.implicitly_wait(10)

    #yield- pausa-puente-nudo --es lo q esta dentro del try de las pruebas
    yield driver

    #teardown
    driver.quit()

@pytest.fixture
def base_url():
    return "https://reqres.in/api"

# Carga variables desde .env si el archivo existe; si no existe, no falla y usa las de la terminal

load_dotenv()

@pytest.fixture
def api_headers():
    api_key = os.getenv("REQRES_API_KEY")
    if not api_key:
        raise ValueError(
            "Falta configurar la variable de entorno REQRES_API_KEY. Leer el README.md"
        )
    return {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }

# item y call son objetos  -- item es la prueba perse y call la info de la etapa de la prueba
# hook captura cuando se dispara un evento
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield #guardo en una var para capturar el driver cuando falló
    report = outcome.get_result()

    # quiero tomar la captura de pantalla justo en el call(s,c,t)

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver is not None:

            carpeta = pathlib.Path("reports/screenshots")
            carpeta.mkdir(parents=True,exist_ok=True)

            archivo = carpeta / f"{item.name}.png" #formato ruta
            #paso de formato ruta a cadena
            driver.save_screenshot(str(archivo))

            # la img en png la incrusto en html en formato de base64
           # Codifica los bytes PNG a base64 (no decodificar)
            imagen = base64.b64encode(archivo.read_bytes()).decode("utf-8")
            extras = getattr(report, "extras", [])
            extras.append(pytest_html.extras.png(imagen, name="Screenshot"))
            report.extras = extras

        