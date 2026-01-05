# módulos de terceros
import time
from selenium.webdriver.common.by import By # para buscar por tipos de elemento
from selenium.webdriver.support.ui import WebDriverWait # para esperar por elementos en selenium
from selenium.webdriver.support import expected_conditions as ec # para condiciones en selenium
from selenium.webdriver.common.keys import Keys # para pulsar teclas especiales (ej: AvPág, ENTER)
from selenium.common.exceptions import TimeoutException #para que funvione el try de la funcion
# módulos propios
from modulo_chromedriver import iniciar_webdriver
#from frikiapps.iniciar_webdriver_uc import iniciar_webdriver
#from config import * variables que se puedan utilizar (user y pass)

def login_google():
    # cargamos la página de login de Google
    driver.get("https://accounts.google.com/")
    try:
        # introducimos el usuario
        e = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "input[type='email']")))
    except TimeoutException:#esto dice que si salta la excption xq se han pasado 3 segundos y no aparece el nik
        print('error: elemento no encontrado al sperar el tiempo')
        return "ERROR" #entoncs la var res seria =ERROR
    e.send_keys("agregar correo@gmail.com")
    e.send_keys(Keys.ENTER)
    try:
        # introducimos el usuario
        e = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "input[type='password']")))
    except TimeoutException:#esto dice que si salta la excption xq se han pasado 3 segundos y no aparece el nik
        print('error: elemento no encontrado al sperar el tiempo')
        return "ERROR" #entoncs la var res seria =ERROR
    # introducimos la contraseña
    e.send_keys("agregar passwoed")
    #e.send_keys(Keys.ENTER)
    #e.find_element(By.XPATH, "//span[text() = 'Siguiente']")
    e = wait.until(ec.element_to_be_clickable((By.ID, "passwordNext")))
    e.click()
    time.sleep(5)
    try:
        # introducimos el usuario
        e = wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, "input[type='password']")))
    except TimeoutException:#esto dice que si salta la excption xq se han pasado 3 segundos y no aparece el nik
        print('error: elemento no encontrado al sperar el tiempo')
        return "ERROR" #entoncs la var res seria =ERROR
    # introducimos la contraseña
    e.send_keys("20569118Nn")
    #e.send_keys(Keys.ENTER)
    #e.find_element(By.XPATH, "//span[text() = 'Siguiente']")
    e = wait.until(ec.element_to_be_clickable((By.ID, "passwordNext")))
    e.click()
    

    ########## MAIN #######################
if __name__ == '__main__':
    # iniciamos webdriver
    driver = iniciar_webdriver(headless=False)
    #se configura el tiempo de espera de los elementos
    wait = WebDriverWait(driver, 10)
    #nos logueamos
    res = login_google()
    if(res=="ERROR"):
        input("ENTER para salir")
        driver.quit()
    input("pulsa letra para salirr")
    driver.quit()