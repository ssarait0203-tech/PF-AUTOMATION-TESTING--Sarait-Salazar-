from selenium.webdriver.common.by import By
from selenium import webdriver
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.logger import logger
from pages.cart_page import CartPage

@pytest.mark.parametrize("usuario,password",[("standard_user","secret_sauce")])
def test_inventory(login_in_driver,usuario,password):
    try:
        driver = login_in_driver
        LoginPage(driver).login_completo(usuario,password)
        inventory_page = InventoryPage(driver)

        # Verificar que hay productos
        assert len(inventory_page.obtener_todos_los_productos()) > 0, "El inventario esta vacio"

        # Verificar vacio el carrito al inicio
        assert inventory_page.obtener_conteo_carrito() == 0

        # Agregar el primer producto
        inventory_page.agregar_primer_producto()

        # Verificar el contador del carrito
        assert inventory_page.obtener_conteo_carrito() == 1
       
    except Exception as e:
        print(f"Error en test_inventory: {e}")
        raise
    
    #Flujo completo: Login -> Añadir -> Checkout -> Finalizar."""
    
def test_03_flujo_compra_completo(login_in_driver):
    
    logger.info
    
    driver = login_in_driver
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    
    login_page = LoginPage(driver)
    login_page.login_completo("standard_user", "secret_sauce")

    # 1. Login ya se hizo con el fixture, verificar URL
    assert "inventory.html" in driver.current_url

    # 2. Añadir producto
    inventory_page.agregar_primer_producto()
    assert inventory_page.obtener_conteo_carrito() == 1
    
    # 3. Navegar y Checkout
    inventory_page.abrir_carrito()
    cart_page.click_checkout()
    
    # 4. Llenar info y finalizar
    cart_page.completar_info_checkout("Sarait", "Salazar", "12345")
    cart_page.finalizar_compra()
    
    # 5. Validación final
    assert "checkout-complete.html" in driver.current_url
    assert "checkout-complete.html" in driver.current_url
    logger.info

