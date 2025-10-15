from ultralytics import YOLO
from pathlib import Path
import cv2
MODEL_PATH = Path(__file__).resolve().parent.parent.parent / 'models' / 'yolov8n.pt'
_model = None

def _load_model():
    global _model
    if _model is None:
        _model = YOLO(str(MODEL_PATH))
    return _model


def detect_markings(image_path, save_crops_dir='tmp_crops'):
    p = Path(save_crops_dir)
    p.mkdir(exist_ok=True)
    try:
        model = _load_model()
        results = model.predict(source=str(image_path), imgsz=640)
        out = []
        img = cv2.imread(str(image_path))
        for i, r in enumerate(results):
            boxes = r.boxes
            for j, box in enumerate(boxes):
                xyxy = box.xyxy[0].cpu().numpy().astype(int)
                x1,y1,x2,y2 = xyxy
                crop = img[y1:y2, x1:x2]
                crop_path = str(p/f'crop_{i}_{j}.jpg')
                cv2.imwrite(crop_path, crop)
                out.append({'crop_path': crop_path, 'bbox': (int(x1),int(y1),int(x2),int(y2))})
        if not out:
            cp = p/'crop_whole.jpg'
            cv2.imwrite(str(cp), img)
            out.append({'crop_path': str(cp), 'bbox': (0,0,img.shape[1], img.shape[0])})
        return out
    except Exception as e:
        img = cv2.imread(str(image_path))
        cp = p/'crop_whole.jpg'
        cv2.imwrite(str(cp), img)
        return [{'crop_path': str(cp), 'bbox': (0,0,img.shape[1], img.shape[0])}]
