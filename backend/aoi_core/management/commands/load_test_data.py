from django.core.management.base import BaseCommand
from aoi_core.models import OEMPart, InspectionImage
from pathlib import Path
class Command(BaseCommand):
    help='Load test OEM data and sample image'
    def handle(self, *args, **kwargs):
        OEMPart.objects.get_or_create(part_no='IC1234', vendor='ACME', marking_patterns=['IC1234'])
        self.stdout.write('Please run sample_data/write_sample_image.py from repo root to create test image file at backend/media/test_sample.jpg')
