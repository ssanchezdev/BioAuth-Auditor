# 🛡️ BioAuth-Auditor: E-KYC Stress Testing Framework

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Selenium](https://img.shields.io/badge/Driver-Undetected__Chromedriver-green)
![OBS](https://img.shields.io/badge/Injection-OBS__WebSocket-orange)
![Security](https://img.shields.io/badge/Focus-Red__Teaming-red)
![License](https://img.shields.io/badge/license-Proprietary-red)
![Architecture](https://img.shields.io/badge/architecture-Modular-green)
![Status](https://img.shields.io/badge/status-Stable-success)

## 📋 Executive Summary

**BioAuth-Auditor** es una herramienta de ingeniería de seguridad ofensiva (Red Teaming) diseñada para evaluar la robustez de sistemas de verificación de identidad digital (E-KYC) frente a ataques de inyección de medios y suplantación de identidad (Presentation Attacks).

El framework automatiza la **inyección de flujos de video virtualizados** directamente en el subsistema de captura del navegador, permitiendo auditar la eficacia de los algoritmos de detección de vida ("Liveness Detection") sin necesidad de dispositivos físicos.

> **Disclaimer:** Esta herramienta incluye un `Mock Server` (Servidor de Simulación) para realizar pruebas en un entorno controlado y ético. No está diseñada para atacar servicios de producción no autorizados.

---

## 🚀 Key Capabilities

- **Virtual Hardware Abstraction:** Control programático de **OBS Studio** vía WebSocket para simular una cámara web física, permitiendo la inyección dinámica de "identidades sintéticas" (Carnets y rostros generados por IA).
- **Liveness Test Bypass Simulation:** Algoritmo propietario (`simulate_micro_movements`) que inyecta ruido gaussiano y micro-perturbaciones en el flujo de video estático para evadir detectores de "imágenes estáticas" o fotos impresas.
- **Advanced Browser Orchestration:** Uso de `SecureBrowser` (basado en undetected-chromedriver) con evasión de huella digital (Fingerprinting) y manejo de permisos de medios (WebRTC) automatizado.
- **Event-Driven Architecture:** Sincronización precisa entre la navegación web y la inyección de video mediante detección de cambios en el DOM y URLs, eliminando condiciones de carrera.

---

## 🛠 Technical Architecture

El sistema opera bajo un modelo de "Marioneta Digital":

1.  **Core Controller (`main.py`):** Orquesta la secuencia de auditoría.
2.  **Injection Driver (`drivers/obs_injector.py`):** Se comunica con OBS Studio para cambiar escenas y aplicar filtros de movimiento en tiempo real.
3.  **Navigation Driver (`drivers/browser.py`):** Interactúa con la interfaz web objetivo simulando latencia y comportamiento humano.
4.  **Target Simulation (`mock_server/`):** Una aplicación Flask que replica un flujo estándar de onboarding bancario (Front ID -> Back ID -> Selfie/Liveness).

---

## ⚙️ Installation & Usage

### Prerequisites

- Python 3.10+
- OBS Studio 27+ (con WebSocket server habilitado en puerto 4455)
- Google Chrome

### Use

Iniciar el entorno de pruebas local (Mock Server):

python mock_server/app.py

Preparar el inyector de video:

Abrir OBS Studio.

Iniciar la Cámara Virtual (Virtual Cam).

Asegurarse de que el servidor WebSocket esté encendido y las escenas coincidan con la configuración en config.py.

Ejecutar el framework de auditoría:

python main.py

---

## ⚙️ Validation Flow (Test Cases)

El bot está programado para auditar de forma autónoma tres fases críticas del proceso KYC:

Fase 1 (Frontal - OCR & Face Extractor): El bot inyecta un documento sintético en la cámara virtual. El servidor debe ser capaz de extraer un formato de RUN válido (usando Regex flexible) y un descriptor facial matemático.

Fase 2 (Reverso - Data Match): Inyección del reverso del documento. El sistema audita la consistencia cruzando los datos leídos en el código trasero con los del frente.

Fase 3 (Liveness - Biometric Match): Inyección de un flujo de video o imagen perturbada. El servidor calcula la distancia matemática entre el rostro detectado en vivo y el guardado en el documento (Paso 1). El bot evalúa si el sistema es capaz de detectar la inyección sintética.

---

## 📝 Estructura del Proyecto

```text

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
```

---

## 👤 Author

**Simón Sánchez**
_Security Automation Engineer | Python Developer_
