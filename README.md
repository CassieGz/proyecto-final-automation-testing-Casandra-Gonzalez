# Proyecto Final — Automation QA (UI & API)

Suite de pruebas automatizadas en **Python** con **Pytest** y **Selenium WebDriver** (patrón **Page Object Model**) para pruebas funcionales de interfaz web, y **Pytest** + **Requests** para pruebas de API sobre **ReqRes**, con lectura de datos desde archivos CSV/JSON y generación de reporte HTML mediante `pytest-html`.

## Estructura del proyecto

* `data/`
  * `products.json`: datos de prueba de productos.
  * `users.csv`: datos de prueba de usuarios.
* `pages/`
  * `cart_page.py`: Page Object del carrito.
  * `inventory_page.py`: Page Object del inventario.
  * `login_page.py`: Page Object del login.
* `reports/`
  * `reporte.html`: reporte HTML generado con `pytest-html`.
* `tests/`
  * `test_cart.py`: pruebas funcionales del carrito.
  * `test_inventory.py`: pruebas funcionales del inventario.
* `tests_api/`
  * `test_api.py`: pruebas de API (ReqRes).
* `utils/`
  * `reader.py`: lectura de archivos CSV y JSON.
* `.env.example`: plantilla de variables de entorno.
* `.gitignore`: archivos excluidos del repositorio.
* `conftest.py`: fixtures y configuración de headers de API.
* `pytest.ini`: configuración de Pytest.
* `requirements.txt`: dependencias de Python del proyecto.
* `README.md`: documentación del proyecto.

## Requisitos previos

* **Python 3.10** o superior.
* **Google Chrome** instalado (para los tests de UI con Selenium).
* API key de [ReqRes](https://reqres.in/) para los tests de API.

## 1. Clonar, crear entorno virtual e instalar dependencias

1. **Clonar el repositorio desde la terminal y entrar a la carpeta:**
   `git clone <url_del_repo_remoto>`
   `cd <nombre_de_la_carpeta_del_proyecto>`.

2. **Crear el entorno virtual (`venv`):**
   `python -m venv venv`

3. **Activar el entorno virtual:**
   * **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
   * **Windows (CMD):** `venv\Scripts\activate.bat`
   * **Linux / macOS:** `source venv/bin/activate`

4. **Qué se instala y cómo?**
   El proyecto utiliza **pytest** (ejecución de pruebas), **selenium** (automatización web), **requests** (peticiones HTTP a la API), **python-dotenv** (carga de variables desde `.env`) y **pytest-html** (generación de reportes HTML), junto con sus dependencias.
   * **Desde `requirements.txt` (recomendado):** `pip install -r requirements.txt`
   * **Manual de paquetes principales (alternativa):** `pip install pytest selenium requests python-dotenv pytest-html`

## 2. Configurar `REQRES_API_KEY`

Los tests de API (`tests_api/test_api.py`) leen la variable de entorno `REQRES_API_KEY`. Podés configurarla de **cualquiera de estas dos formas**:

### Opción A: Con archivo `.env` (recomendado)
1. Copiá `.env.example` como `.env` en la raíz del proyecto (`Copy-Item .env.example .env` en PowerShell o `cp .env.example .env` en Linux/macOS/Git Bash).
2. Abrí `.env` y completá tu clave: `REQRES_API_KEY=tu_api_key_aqui`.

### Opción B: Variable temporal en la terminal (sin crear `.env`)
Definí la variable solo para la sesión actual de la terminal antes de ejecutar `pytest`:
* **Windows (PowerShell):** `$env:REQRES_API_KEY="tu_api_key_asignada"`
* **Windows (CMD):** `set REQRES_API_KEY=tu_api_key_asignada`
* **Linux / macOS (Bash/Zsh):** `export REQRES_API_KEY="tu_api_key_asignada"`

## 3. Ejecutar las pruebas y generar el reporte HTML

Con `(venv)` activado y `REQRES_API_KEY` configurada:

* **Todas las pruebas:** `pytest -v`
* **Solo pruebas de UI:** `pytest tests/ -v`
* **Solo pruebas de API:** `pytest tests_api/ -v`
* **Generar o actualizar el reporte HTML (`reports/reporte.html`) con `pytest-html`:** `pytest -v --html=reports/reporte.html --self-contained-html`

## Seguridad

* `.env` va en la carpeta `.gitignore`
* El archivo `.env.example` se renombra a `.env` al clonarse y se edita la api-key con la asignada por https://reqres.in/
```

