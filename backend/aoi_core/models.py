from django.db import models
class OEMPart(models.Model):
    part_no = models.CharField(max_length=200, unique=True)
    vendor = models.CharField(max_length=200, blank=True)
    marking_patterns = models.JSONField(default=list, blank=True)
    datasheet_url = models.URLField(blank=True, null=True)
    def __str__(self):
        return f"{self.part_no} ({self.vendor})"

class InspectionImage(models.Model):
    image = models.ImageField(upload_to='inspections/')
    camera_id = models.CharField(max_length=50, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    lot_no = models.CharField(max_length=100, blank=True)

class InspectionResult(models.Model):
    image = models.ForeignKey(InspectionImage, on_delete=models.CASCADE)
    detected_text = models.TextField(blank=True)
    verdict = models.CharField(max_length=10, choices=[('PASS','PASS'),('REVIEW','REVIEW'),('FAIL','FAIL')], default='REVIEW')
    confidence = models.FloatField(default=0.0)
    model_version = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
