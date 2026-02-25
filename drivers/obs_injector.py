import time
import random
import logging
import obsws_python as obs  # Requiere pip install obsws-python

# Configuración de Logging
logger = logging.getLogger("MediaInjectionDriver")

class MediaInjector:
    """
    Controlador para inyección de flujos multimedia virtuales.
    Utiliza OBS Studio como backend para virtualizar entradas de cámara
    y simular pruebas de vida (Liveness Tests).
    """

    def __init__(self, host='localhost', port=4455, password='', scene_name='Escena'):
        self.host = host
        self.port = port
        self.password = password
        self.scene_name = scene_name
        self.client = None
        self._connected = False

    def connect(self):
        """Establece conexión WebSocket con OBS Studio."""
        try:
            self.client = obs.ReqClient(host=self.host, port=self.port, password=self.password)
            self._connected = True
            logger.info(f"Conectado a OBS Studio en {self.host}:{self.port}")
        except Exception as e:
            logger.error(f"Fallo al conectar con OBS: {e}")
            raise ConnectionError("No se pudo conectar a OBS. ¿Está abierto y el WebSocket habilitado?")

    def start_virtual_cam(self):
        """Activa la salida de cámara virtual."""
        if not self._connected: self.connect()
        try:
            self.client.start_virtual_cam()
            logger.info("Cámara Virtual activada.")
        except Exception:
            # A veces falla si ya está activa, lo ignoramos
            pass

    def stop_virtual_cam(self):
        """Desactiva la salida de cámara virtual."""
        if self._connected:
            self.client.stop_virtual_cam()

    def load_identity(self, source_name: str):
        """
        Activa una fuente específica y asegura que las demás estén apagadas.
        Versión Depurada para diagnósticos.
        """
        logger.info(f"--- CAMBIO DE IDENTIDAD: Intentando activar '{source_name}' ---")
        try:
            # Obtenemos la lista de items en la escena
            scene_items = self.client.get_scene_item_list(name=self.scene_name).scene_items
            
            target_found = False
            
            for item in scene_items:
                name = item['sourceName']
                item_id = item['sceneItemId']
                
                # Si es la fuente que queremos, la ENCENDEMOS
                if name == source_name:
                    logger.info(f"✅ ENCENDIENDO fuente: {name} (ID: {item_id})")
                    self.client.set_scene_item_enabled(
                        scene_name=self.scene_name, 
                        item_id=item_id, 
                        enabled=True
                    )
                    target_found = True
                
                # Si NO es la fuente que queremos, la APAGAMOS explícitamente
                else:
                    # Solo apagamos si estaba encendida para ahorrar recursos, o forzamos false
                    if item['sceneItemEnabled']:
                        logger.info(f"⛔ APAGANDO fuente: {name} (ID: {item_id})")
                        self.client.set_scene_item_enabled(
                            scene_name=self.scene_name, 
                            item_id=item_id, 
                            enabled=False
                        )

            if not target_found:
                logger.error(f"❌ ERROR CRÍTICO: La fuente '{source_name}' NO EXISTE en la escena '{self.scene_name}'.")
                return False
                
            return True

        except Exception as e:
            logger.error(f"Excepción al cambiar fuente: {e}")
            return False

    def simulate_micro_movements(self, source_name: str, duration: float = 2.0, intensity: float = 1.5):
        """
        Simula movimientos naturales (respiración/pulso) para evadir detección de estática.
        Refactorización de tu función 'perturbar_fuente_activa'.
        """
        logger.debug(f"Simulando micro-movimientos en {source_name} por {duration}s")
        
        try:
            # Obtener ID y Transformación Original
            item_id_resp = self.client.get_scene_item_id(scene_name=self.scene_name, source_name=source_name)
            item_id = item_id_resp.scene_item_id
            
            transform_resp = self.client.get_scene_item_transform(scene_name=self.scene_name, item_id=item_id)
            original_transform = transform_resp.scene_item_transform

            start_time = time.time()
            
            while time.time() - start_time < duration:
                # Crear copia para modificar
                new_transform = original_transform.copy()
                
                # Calcular perturbación aleatoria (Jitter)
                shift_x = random.uniform(-intensity, intensity)
                shift_y = random.uniform(-intensity, intensity)
                rotation = random.uniform(-intensity/10, intensity/10)
                
                new_transform['positionX'] += shift_x
                new_transform['positionY'] += shift_y
                new_transform['rotation'] += rotation
                
                # Eliminamos claves que OBS rechaza si se envían de vuelta
                for key in ['boundsWidth', 'boundsHeight', 'boundsType', 'cropLeft', 'cropRight', 'cropTop', 'cropBottom']:
                     new_transform.pop(key, None)

                self.client.set_scene_item_transform(
                    scene_name=self.scene_name,
                    item_id=item_id,
                    transform=new_transform
                )
                
                # Frecuencia de actualización (60fps aprox)
                time.sleep(0.016) 

        except Exception as e:
            logger.error(f"Error en simulación de liveness: {e}")
        
        finally:
            # Restaurar posición original (Safety reset)
            if 'original_transform' in locals():
                # Limpieza de seguridad también aquí
                for key in ['boundsWidth', 'boundsHeight', 'boundsType', 'cropLeft', 'cropRight', 'cropTop', 'cropBottom']:
                     original_transform.pop(key, None)
                     
                self.client.set_scene_item_transform(
                    scene_name=self.scene_name,
                    item_id=item_id,
                    transform=original_transform
                )

    def disconnect(self):
        # La librería obsws_python maneja la desconexión automáticamente al destruir el objeto,
        # pero podemos forzar limpieza aquí si es necesario.
        self.stop_virtual_cam()