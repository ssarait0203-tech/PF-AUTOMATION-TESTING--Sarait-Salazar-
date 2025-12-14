import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from selenium.webdriver.chrome.options import Options

import pathlib
from datetime import datetime
import time

target = pathlib.Path("reports/screens")
target.mkdir(parents=True, exist_ok=True)

@pytest.fixture(scope="session")
def get_login_data(request):
    """Proporciona datos parametrizados de login desde CSV."""
    # Usamos la función ya definida en utils.datos
    from utils.datos import leer_csv_login
    return leer_csv_login("datos/data_login.csv")

@pytest.fixture(scope="session")
def get_product_names(request):
    """Proporciona nombres de productos desde JSON."""
    from utils.lector_json import leer_json_productos
    # Asume que leer_json_productos solo devuelve los nombres (lista de strings)
    return leer_json_productos("datos/productos.json")

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--incognito")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def login_in_driver(driver):
    LoginPage(driver).abrir_pagina()
    return driver

@pytest.fixture
def url_base():
    return "https://jsonplaceholder.typicode.com/posts"

@pytest.fixture
def header_request():
    return {}

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome = yield

    report = outcome.get_result()

    if report.when in ("setup","call") and report.failed:
        driver = item.funcargs.get("driver",None)
        
        if driver:
            timestamp_comun= datetime.now().strftime("%Y%m%d_%H%M%S")
            timestamp_unix = int(time.time())
            file_name= target / f"{report.when}_{item.name}_{timestamp_unix}.png"
            driver.save_screenshot(str(file_name))