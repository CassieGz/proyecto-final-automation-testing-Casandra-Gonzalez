# Proyecto Final — Automation QA (UI, API & BDD)

Suite de pruebas automatizadas en **Python** con **Pytest** y **Selenium WebDriver** (patrón **Page Object Model**) para pruebas funcionales de interfaz web, **Pytest** + **Requests** para pruebas de API sobre **ReqRes**, y escenarios **BDD en Gherkin** con **Behave**, con lectura de datos desde archivos CSV/JSON, logging, capturas ante fallos y generación de reporte HTML mediante `pytest-html`.

## Estructura del proyecto

```text
proyecto-final-automation-testing-Casandra-Gonzalez/
├── data/               # Datos de prueba externos
│   ├── products.json
│   └── users.csv
├── features/           # Escenarios BDD en Gherkin con Behave
│   ├── steps/
│   │   └── login_steps.py
│   ├── environment.py
│   └── login.feature
├── logs/               # Archivos de log generados automáticamente
├── pages/              # Page Objects (UI)
│   ├── cart_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── reports/            # Reportes pytest-html y capturas ante fallos
│   ├── screenshots/
│   └── reporte.html
├── tests/              # Tests UI (Selenium y Pytest)
│   ├── test_cart.py
│   ├── test_inventory.py
│   └── test_login.py
├── tests_api/          # Tests API (Requests)
│   └── test_api.py
├── utils/              # Utilidades de soporte
│   ├── logger.py
│   └── reader.py
├── venv/               # Entorno virtual
├── .env                # Variables locales
├── .env.example        # Plantilla .env
├── .gitignore          # Exclusiones Git
├── conftest.py         # Fixtures y headers
├── pytest.ini          # Config Pytest
├── README.md           # Documentación
└── requirements.txt
```


## Requisitos previos
- Python 3.10 o superior.

- Google Chrome instalado (para los tests de UI con Selenium y escenarios BDD).

- API key de ReqRes para los tests de API.

## 1. Clonar, crear entorno virtual e instalar dependencias
- Clonar el repositorio desde la terminal y entrar a la carpeta:
git clone <url_del_repo_remoto>
cd <nombre_de_la_carpeta_del_proyecto>

- Crear el entorno virtual (venv):
python -m venv venv

- Activar el entorno virtual:

Windows (PowerShell): venv\Scripts\Activate.ps1

Windows (CMD): venv\Scripts\activate.bat

Linux / macOS: source venv/bin/activate

### ¿Qué se instala y cómo?
El proyecto utiliza pytest (ejecución de pruebas), selenium (automatización web), requests (peticiones HTTP a la API), behave (escenarios BDD en Gherkin), pytest-check (múltiples validaciones por prueba), pytest-rerunfailures (reintentos ante fallos), python-dotenv (carga de variables desde .env) y pytest-html (reportes HTML), junto con sus utilidades internas de logging (utils/logger.py), lectura de datos (utils/reader.py) y capturas (reports/screenshots/).

- Desde requirements.txt (recomendado):
pip install -r requirements.txt

- Manual de paquetes principales (alternativa):
pip install pytest selenium requests behave pytest-check pytest-rerunfailures python-dotenv pytest-html

- Actualizar requirements.txt tras instalar paquetes:
pip freeze > requirements.txt

## 2. Configurar REQRES_API_KEY
Los tests de API (tests_api/test_api.py) leen la variable de entorno REQRES_API_KEY. Podés configurarla de cualquiera de estas dos formas:

### Opción A:
Con archivo .env (recomendado)
Copiá .env.example como .env en la raíz del proyecto (Copy-Item .env.example .env en PowerShell o cp .env.example .env en Linux/macOS/Git Bash).

Abrí .env y completá tu clave: REQRES_API_KEY=tu_api_key_aqui.

### Opción B:
Variable temporal en la terminal (sin crear .env)
Definí la variable solo para la sesión actual de la terminal antes de ejecutar pytest:

Windows (PowerShell): $env:REQRES_API_KEY="tu_api_key_asignada"

Windows (CMD): set REQRES_API_KEY=tu_api_key_asignada

Linux / macOS (Bash/Zsh): export REQRES_API_KEY="tu_api_key_asignada"

## 3. Ejecutar las pruebas, BDD, logging y reporte HTML
Con (venv) activado y REQRES_API_KEY configurada:

- Todas las pruebas (Pytest UI + API): pytest -v

- Solo pruebas de UI: pytest tests/ -v

- Solo pruebas de API: pytest tests_api/ -v

- Pruebas con reintentos ante fallos
(pytest-rerunfailures): pytest -v --reruns 2 --reruns-delay 5

- Escenarios BDD en Gherkin (Behave): behave

- Generar o actualizar el reporte HTML (reports/reporte.html) con pytest-html:
pytest -v --html=reports/reporte.html --self-contained-html

- Los registros de ejecución se generan en logs/ (creándose la carpeta automáticamente si no existe) y las capturas de pantalla ante fallos se guardan en reports/screenshots/.

##Seguridad
.env va en .gitignore

El archivo .env.example se copia/renombra a .env después de clonar y se edita la api-key con la asignada por https://reqres.in/
