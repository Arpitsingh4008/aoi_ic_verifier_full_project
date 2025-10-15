# AOI IC Marking Verifier (Django + YOLOv8 + EasyOCR)

## Quick summary
This project provides an end-to-end AOI IC marking verification system using Django for backend, Celery for asynchronous jobs, YOLOv8 for marking-region detection and EasyOCR for optical character recognition. It includes scraping stubs and verification logic.

## Requirements
- Docker & docker-compose
- (Optional) GPU for model training / inference
- Linux / macOS / Windows (Docker)

## Quickstart (Docker - recommended)
1. Clone repo
2. Run `./download_models.sh` to get small models
3. `docker-compose up --build`
4. `docker-compose exec backend python manage.py migrate`
5. `docker-compose exec backend python manage.py loaddata test_fixture.json` or `python manage.py load_test_data`
6. Visit `http://localhost:8000/admin` (create superuser if needed) or `http://localhost:8000/api/inspect/` to test

## Notes
- The project defaults to using YOLOv8n pre-trained weights for demo. Replace with your own trained weights for production.
- Lighting setup and camera capture quality drastically affect OCR accuracy.
