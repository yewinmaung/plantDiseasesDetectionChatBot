from ultralytics import YOLO
import os

class Detector:
    def __init__(self, model_path="best.pt"):
        self.model = YOLO(model_path)
        self.names = self.model.names

    def detect(self, image_path):
        results = self.model(image_path)
        r = results[0]

        if r.boxes is None:
            return "Unknown", 0, None

        box = r.boxes[0]
        cls_id = int(box.cls[0])
        disease = self.names[cls_id]
        confidence = round(float(box.conf[0]) * 100, 2)

        os.makedirs("static/results", exist_ok=True)
        output_path = "static/results/" + os.path.basename(image_path)
        r.save(filename=output_path)

        return disease, confidence, output_path
