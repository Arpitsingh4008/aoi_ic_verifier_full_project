System components:
- Camera + Lighting -> Image capture -> Django upload or direct to filesystem
- Django REST API -> enqueue Celery job
- Celery worker -> runs detect_markings -> crops -> easyocr -> verifier -> DB
- Dashboard / Admin -> view results, manual override, mark samples for retrain
- Optional edge: Jetson runs detection+ocr and pushes results to central server
