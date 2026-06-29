# 👁️ VISION — Detección de objetos en vivo

Proyecto de pruebas de **visión por computadora con IA**: detecta objetos en tiempo real
usando la webcam del navegador, con el procesamiento corriendo 100% local (sin servicios
externos ni costos de nube).

## 🛠️ Tecnologías usadas

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI-444?logo=gunicorn&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![Ultralytics YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-111?logo=ultralytics&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)

- **Backend**: Python + FastAPI + Uvicorn — expone el endpoint de inferencia
- **IA / Modelo**: YOLOv8 (Ultralytics) sobre PyTorch, entrenado en el dataset COCO (80 clases)
- **Procesamiento de imagen**: OpenCV + NumPy
- **Frontend**: HTML5 + JavaScript puro (sin frameworks) — `getUserMedia` para la webcam y `<canvas>` para dibujar las detecciones

## ✨ Características

- 🎯 Detección en tiempo real de 80 clases (personas, vehículos, animales, objetos comunes, etc.)
- 🟩 Cajas y etiquetas con nivel de confianza dibujadas en vivo sobre el video
- ☀️ Sliders de brillo/contraste ajustables en vivo
- 📐 Indicador de la resolución real que entrega la cámara
- ⏸️ Botón de pausa/reanudar

## 📂 Estructura

```
VISION/
├── backend/
│   └── main.py        # API FastAPI: endpoint POST /detect
├── static/
│   └── index.html      # Frontend: captura webcam, controles, dibuja detecciones
├── models/
│   └── yolov8n.pt       # Pesos del modelo (se descarga solo la primera vez)
├── venv/                # Entorno virtual de Python
├── requirements.txt
└── README.md
```

## 📋 Requisitos

- Python 3.12
- Navegador con acceso a webcam (Chrome/Edge recomendado)

## ▶️ Cómo ejecutar

```
cd c:/xampp/htdocs/VISION
./venv/Scripts/python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Abrir en el navegador: **http://127.0.0.1:8000**

El navegador pedirá permiso de cámara. Las detecciones se dibujan en vivo sobre el video.

## ⏹️ Cómo detenerlo

Si lo corriste en una terminal en primer plano: `Ctrl+C`.

Si quedó corriendo en segundo plano:

```
tasklist | findstr python
taskkill /PID <pid> /F
```

## 🔌 API

`POST /detect`

```json
{ "image": "data:image/jpeg;base64,..." }
```

Respuesta:

```json
{
  "detections": [
    { "label": "person", "confidence": 0.87, "box": [x1, y1, x2, y2] }
  ]
}
```

## 🎛️ Personalización

- **Más precisión, menos velocidad**: cambiar `models/yolov8n.pt` por `yolov8s.pt` o `yolov8m.pt`
  en `backend/main.py` (Ultralytics los descarga automáticamente al usarlos por primera vez)
- **Umbral de confianza**: ajustar `conf=0.4` en `model.predict(...)` en `backend/main.py`

## 🚀 Posibles próximos pasos

- 🔢 Conteo de objetos por clase y alertas por zona
- 🛰️ Seguimiento (tracking) de objetos entre frames
- 🙂 Reconocimiento facial, OCR o pose estimation como módulos adicionales
- 🎬 Grabar snapshots/clips cuando se detecta una clase específica
