import os

# --- CONFIGURACIÓN DEL OBJETIVO ---
MOCK_SERVER_HOST = "localhost"
MOCK_SERVER_PORT = 5000
TARGET_URL = f"http://{MOCK_SERVER_HOST}:{MOCK_SERVER_PORT}"

# --- CONFIGURACIÓN DE OBS STUDIO ---
OBS_HOST = "localhost"
OBS_PORT = 4455
OBS_PASSWORD = ""
OBS_SCENE_NAME = "Escena"

# Mapeo de Nombres Lógicos -> Nombres en OBS
OBS_SOURCES = {
    "front": "front_id",
    "back": "back_id",
    "selfie": "selfie_face"
}

# --- PARÁMETROS DE NAVEGACIÓN ---
BROWSER_TIMEOUT = 15        # Segundos máx para esperar un elemento
LIVENESS_DURATION = 3.5     # Duración de la perturbación
LIVENESS_INTENSITY = 3.0    # Intensidad del movimiento
MAX_LIVENESS_RETRIES = 3    # Intentos si falla la luz/movimiento