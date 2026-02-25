from flask import Flask, render_template, redirect, url_for, request
import time
import random

app = Flask(__name__)

# Configuración de simulación
SIMULATE_LATENCY = True  # Simula lentitud de red

def random_delay(min_sec=0.5, max_sec=1.5):
    """Simula latencia de procesamiento del servidor."""
    if SIMULATE_LATENCY:
        time.sleep(random.uniform(min_sec, max_sec))

@app.route('/')
def index():
    """Página de inicio (Términos y Condiciones)."""
    return render_template('index.html')

@app.route('/start-validation', methods=['POST'])
def start_validation():
    """Inicia el flujo."""
    random_delay()
    return redirect(url_for('step_front'))

@app.route('/step/front')
def step_front():
    """Paso 1: Foto Frontal."""
    return render_template('step_front.html')

@app.route('/step/back')
def step_back():
    """Paso 2: Foto Trasera."""
    return render_template('step_back.html')

@app.route('/step/selfie')
def step_selfie():
    """Paso 3: Selfie (Biometría facial)."""
    return render_template('step_selfie.html')

@app.route('/process-step/<step_name>', methods=['POST'])
def process_step(step_name):
    """
    Procesa la foto subida (simulado).
    Aquí es donde tu script hace clic en 'Continuar'.
    """
    # Simulamos un tiempo de "validación de imagen"
    time.sleep(2) 
    
    if step_name == 'front':
        return redirect(url_for('step_back'))
    elif step_name == 'back':
        return redirect(url_for('step_selfie'))
    elif step_name == 'selfie':
        return redirect(url_for('validation_success'))
    return redirect(url_for('index'))

@app.route('/custom-success')
def validation_success():
    """Página final de éxito."""
    return render_template('success.html')

@app.route('/custom-error')
def validation_fail():
    """Página de error."""
    return render_template('fail.html')

if __name__ == '__main__':
    print(">>> MOCK SERVER E-KYC INICIADO EN PUERTO 5000")
    print(">>> Esperando tráfico del BioAuth-Auditor...")
    app.run(host='0.0.0.0', port=5000, debug=True)