from celery import shared_task
from .models import InspectionImage, InspectionResult, OEMPart
from .ai.detect import detect_markings
from .ai.ocr import read_text
from .ai.verifier import verify_marking

@shared_task(bind=True)
def run_inspection_task(self, image_id):
    img = InspectionImage.objects.get(id=image_id)
    path = img.image.path
    crops = detect_markings(path)
    all_texts = []
    best_conf = 0.0
    combined_text = ''
    for c in crops:
        txt, conf = read_text(c['crop_path'])
        all_texts.append((txt, conf))
        if conf > best_conf:
            best_conf = conf
            combined_text = txt
    verdict, score = verify_marking(combined_text)
    res = InspectionResult.objects.create(image=img, detected_text=combined_text, verdict=verdict, confidence=best_conf, model_version='yolov8n+easyocr-v1')
    return {'inspection_id': img.id, 'result_id': res.id, 'verdict': verdict}
