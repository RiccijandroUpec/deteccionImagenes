import base64
import io

import cv2
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from ultralytics import YOLO

app = FastAPI(title="VISION - Object Detection")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

model = YOLO("models/yolov8n.pt")


class FrameRequest(BaseModel):
    image: str  # base64-encoded JPEG/PNG, with or without data URL prefix


def decode_image(data_url: str) -> np.ndarray:
    if "," in data_url:
        data_url = data_url.split(",", 1)[1]
    raw = base64.b64decode(data_url)
    arr = np.frombuffer(raw, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    return img


@app.post("/detect")
def detect(req: FrameRequest):
    img = decode_image(req.image)
    if img is None:
        return {"detections": []}

    results = model.predict(img, verbose=False, conf=0.4)[0]

    detections = []
    for box in results.boxes:
        x1, y1, x2, y2 = box.xyxy[0].tolist()
        detections.append({
            "label": model.names[int(box.cls[0])],
            "confidence": round(float(box.conf[0]), 3),
            "box": [round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1)],
        })

    return {"detections": detections}


app.mount("/", StaticFiles(directory="static", html=True), name="static")
