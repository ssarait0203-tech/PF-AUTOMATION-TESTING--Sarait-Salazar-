from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from utils.logger import logger

class CartPage:

    # Selectores
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _CART_ITEM_NAME = (By.CLASS_NAME,"inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    FIRSTNAME_INPUT = (By.ID, "first-name")
    LASTNAME_INPUT = (By.ID, "last-name")
    POSTALCODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUCCESS_CONTAINER = (By.ID, "checkout_complete_container")
    SUCCESS_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self,driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver,10)

    def obtener_productos_carrito(self):
        productos = self.wait.until(EC.visibility_of_all_elements_located(self._CART_ITEMS))
        return productos
    
    def obtener_nombre_producto_carrito(self):
        nombre_producto = self.wait.until(EC.visibility_of_element_located(self._CART_ITEM_NAME))
        return nombre_producto.text
    
    def click_checkout(self):
        logger.info("Iniciando el proceso de Checkout.")
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()
        
    def completar_info_checkout(self, nombre, apellido, zip):
        logger.info("Llenando formulario de datos personales.")
        self.wait.until(EC.visibility_of_element_located(self.FIRSTNAME_INPUT)).send_keys(nombre)
        self.driver.find_element(*self.LASTNAME_INPUT).send_keys(apellido)
        self.driver.find_element(*self.POSTALCODE_INPUT).send_keys(zip)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def finalizar_compra(self):
        logger.info("Finalizando la compra.")
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()
        self.wait.until(EC.url_contains("checkout-complete.html"))
        
    def validar_compra_exitosa(self):
        self.wait.until(EC.url_contains("checkout-complete.html"))
    
        try:
            self.wait.until(EC.visibility_of_element_located(self.SUCCESS_CONTAINER))
            self.wait.until(EC.visibility_of_element_located(self.SUCCESS_HEADER))
            header_text = self.driver.find_element(*self.SUCCESS_HEADER).text
        
            if "THANK YOU" in header_text:
                return True
            else: 
                return False
            
        except TimeoutException:
            return False
       