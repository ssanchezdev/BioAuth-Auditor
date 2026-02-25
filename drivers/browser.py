import time
import random
import logging
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException

# Configuración de Logging
logger = logging.getLogger("BrowserDriver")

class SecureBrowser:
    """
    Controlador de navegador endurecido para pruebas de seguridad.
    Encapsula 'undetected_chromedriver' con configuraciones de evasión de WAF
    y manejo robusto de interacciones DOM.
    """

    def __init__(self, headless=False, proxy=None):
        self.headless = headless
        self.proxy = proxy
        self.driver = None
        self.wait_timeout = 20

    def start(self):
        """Inicializa la instancia de Chrome con flags de seguridad y media."""
        logger.info("Inicializando SecureBrowser...")
        options = uc.ChromeOptions()

        # --- CONFIGURACIÓN CRÍTICA PARA INYECCIÓN DE VIDEO ---
        # Permite usar la cámara virtual de OBS sin popups de permiso
        options.add_argument("--use-fake-ui-for-media-stream")
        options.add_argument("--disable-user-media-security")
        
        # --- CONFIGURACIÓN DE EVASIÓN Y ESTABILIDAD ---
        options.add_argument("--no-first-run")
        options.add_argument("--password-store=basic")
        options.add_argument("--disable-popup-blocking")
        
        if self.proxy:
            options.add_argument(f'--proxy-server={self.proxy}')
            logger.info(f"Configurado con Proxy: {self.proxy}")

        try:
            self.driver = uc.Chrome(options=options, headless=self.headless)
            # Ajuste de tamaño de ventana aleatorio para evitar fingerprinting por resolución
            width = random.randint(1024, 1920)
            height = random.randint(768, 1080)
            self.driver.set_window_size(width, height)
            logger.info(f"Navegador iniciado exitosamente ({width}x{height}).")
            return True
        except Exception as e:
            logger.critical(f"Fallo al iniciar el driver: {e}")
            return False

    def navigate_to(self, url):
        """Navegación segura con manejo de errores."""
        if not self.driver: return False
        try:
            logger.info(f"Navegando a: {url}")
            self.driver.get(url)
            return True
        except Exception as e:
            logger.error(f"Error navegando a {url}: {e}")
            return False

    def human_click(self, selector, by=By.CSS_SELECTOR, description="Elemento"):
        """
        Intenta hacer clic en un elemento simulando latencia humana.
        Si falla el clic normal, intenta con JavaScript (fallback).
        """
        try:
            wait = WebDriverWait(self.driver, 10)
            element = wait.until(EC.element_to_be_clickable((by, selector)))
            
            # Simular duda humana antes de clickear
            time.sleep(random.uniform(0.3, 0.8))
            
            # Intentar scroll para visibilidad
            self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", element)
            time.sleep(0.5)
            
            element.click()
            logger.debug(f"Click exitoso en: {description}")
            return True
            
        except TimeoutException:
            logger.warning(f"Timeout buscando: {description}")
            return False
        except WebDriverException:
            logger.warning(f"Click interceptado en {description}. Intentando JS Force Click...")
            try:
                # Fallback: Click forzado por JS
                element = self.driver.find_element(by, selector)
                self.driver.execute_script("arguments[0].click();", element)
                return True
            except Exception as e:
                logger.error(f"Fallo total al clickear {description}: {e}")
                return False

    def wait_for_url_contains(self, text, timeout=10):
        """
        Detiene la ejecución hasta que la URL del navegador contenga el texto esperado.
        Esencial para sincronizar pasos.
        """
        try:
            logger.info(f"Esperando navegación a ruta que contenga: '{text}'...")
            WebDriverWait(self.driver, timeout).until(
                lambda d: text in d.current_url
            )
            return True
        except TimeoutException:
            logger.warning(f"Timeout esperando URL con: {text}. URL actual: {self.driver.current_url}")
            return False
        
    def wait_for_spinner(self, selector="#spinner", timeout=15):
        """Espera a que desaparezcan los indicadores de carga (spinners)."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located((By.CSS_SELECTOR, selector))
            )
            return True
        except TimeoutException:
            logger.warning("El spinner no desapareció a tiempo.")
            return False

    def get_current_url(self):
        """Retorna la URL actual de forma segura."""
        try:
            return self.driver.current_url
        except:
            return ""

    def quit(self):
        """Cierra el navegador y limpia recursos."""
        if self.driver:
            try:
                self.driver.quit()
                logger.info("Navegador cerrado correctamente.")
            except Exception:
                pass
            self.driver = None

    def inject_js(self, script):
        """Ejecuta Javascript arbitrario en la página."""
        if self.driver:
            return self.driver.execute_script(script)