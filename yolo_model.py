
from ultralytics import YOLO

def load_yolo_model():
    # Load YOLOv8 model (pre-trained on COCO dataset)
    model = YOLO("yolov8n.pt")  # Use the appropriate model
    return model

def detect_objects(model, frame):
    # Perform object detection
    results = model(frame)
    return results

            