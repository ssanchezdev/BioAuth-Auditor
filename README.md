BioAuth-Auditor: Framework de Pruebas de Resiliencia Biométrica

📌 Descripción del Proyecto

BioAuth-Auditor es un framework de automatización diseñado para auditar y evaluar la robustez de los flujos de verificación de identidad digital (KYC/eKYC).

El proyecto simula técnicas avanzadas de Presentation Attack (Ataques de Presentación) utilizando inyección de video en tiempo real mediante OBS Studio y automatización web con Selenium, para evaluar cómo los sistemas responden a intentos de evasión de pruebas de vida (Liveness) y validación OCR.

Este repositorio incluye tanto el Framework de Auditoría (Cliente Atacante) como un Entorno de Pruebas (Mock Server) que implementa controles reales de biometría facial y OCR en el navegador.

⚠️ Aviso Legal: Este proyecto ha sido desarrollado con fines estrictamente educativos y de investigación en ciberseguridad (Red Teaming / QA Automation). Solo debe ejecutarse en entornos controlados, locales y autorizados. No utilizar para vulnerar sistemas de terceros.

🚀 Arquitectura y Tecnologías

El proyecto se divide en dos componentes principales:

Mock Server (Entorno Objetivo): Un servidor web basado en Flask que simula un flujo bancario o corporativo real.

Tesseract.js: Motor OCR ejecutado en el cliente para la extracción de datos (RUN/ID) desde documentos, implementando técnicas de binarización y alto contraste para mejorar la lectura.

Face-API.js: Motor de inteligencia artificial basado en TensorFlow para la detección de rostros, extracción de descriptores faciales y cálculo de distancia euclidiana (Validación 1:1 estricta con umbral < 0.55).

Auditor Bot (Ejecutor de Pruebas): Script en Python que orquesta y automatiza la prueba.

Undetected-Chromedriver: Evade los sistemas anti-bot más comunes para permitir una automatización y navegación indetectable.

OBS WebSocket / PyOBS: Permite la inyección dinámica de flujos de medios (imágenes/video) directamente al hardware virtual de la cámara, puenteando los diálogos de permisos del navegador.

Simulación de Liveness: Implementa algoritmos de perturbación visual y micro-movimientos sobre imágenes estáticas para evaluar la sensibilidad y engañar a los detectores de vida básicos.

⚙️ Flujo de Validación (Casos de Prueba)

El bot está programado para auditar de forma autónoma tres fases críticas del proceso KYC:

Fase 1 (Frontal - OCR & Face Extractor): El bot inyecta un documento sintético en la cámara virtual. El servidor debe ser capaz de extraer un formato de RUN válido (usando Regex flexible) y un descriptor facial matemático.

Fase 2 (Reverso - Data Match): Inyección del reverso del documento. El sistema audita la consistencia cruzando los datos leídos en el código trasero con los del frente.

Fase 3 (Liveness - Biometric Match): Inyección de un flujo de video o imagen perturbada. El servidor calcula la distancia matemática entre el rostro detectado en vivo y el guardado en el documento (Paso 1). El bot evalúa si el sistema es capaz de detectar la inyección sintética.

📋 Requisitos Previos

Python 3.10 o superior.

OBS Studio instalado y configurado.

Plugins de OBS requeridos: OBS Virtual Camera (nativo en versiones recientes) y configuración de WebSocket Server activa.

Dependencias listadas en el archivo requirements.txt.

🛠️ Instalación y Uso

Iniciar el entorno de pruebas local (Mock Server):

python mock_server/app.py

Preparar el inyector de video:

Abrir OBS Studio.

Iniciar la Cámara Virtual (Virtual Cam).

Asegurarse de que el servidor WebSocket esté encendido y las escenas coincidan con la configuración en config.py.

Ejecutar el framework de auditoría:

python main.py

📝 Estructura del Proyecto

BioAuth-Auditor/
├── main.py # Orquestador principal del bot
├── config.py # Configuraciones (URLs, OBS Host, retries)
├── src/
│ ├── browser.py # Clase manejadora de Undetected Chromedriver
│ ├── obs_injector.py # Clase para conexión WebSocket con OBS
│ └── utils.py # Herramientas de logging y consola
├── mock_server/
│ ├── app.py # Servidor Flask objetivo
│ ├── static/ # Assets estáticos (CSS, JS)
│ └── templates/ # Plantillas HTML con motores IA y OCR
├── content/
| ├──jennifer/ # Carnet utilizado
| └──obs_mock/ # Plantilla de obs (Escena)
├── requirements.txt # Dependencias de Python
└── README.md
