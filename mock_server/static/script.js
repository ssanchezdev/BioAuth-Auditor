// Solicita acceso a la cámara real (o virtual de OBS)
async function startCamera() {
    const video = document.getElementById('webcam');
    if (!video) return;

    try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        video.srcObject = stream;
    } catch (err) {
        console.error("Error accediendo a cámara:", err);
        // Si falla, mostramos un placeholder para que no se rompa la UI
        video.style.background = "#333";
    }
}

function takePhoto() {
    // Simula que se tomó la foto escondiendo el botón de cámara y mostrando "Continuar"
    document.querySelector('.btn-camera').style.display = 'none';
    document.getElementById('nextForm').style.display = 'block';
}

function showSpinner() {
    document.getElementById('spinner').style.display = 'flex';
}

function resetCamera() {
    document.querySelector('.btn-camera').style.display = 'block';
    document.getElementById('nextForm').style.display = 'none';
}

// Iniciar cámara al cargar
window.addEventListener('load', startCamera);