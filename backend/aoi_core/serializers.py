from rest_framework import serializers
from .models import InspectionImage, InspectionResult, OEMPart
class InspectionImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = InspectionImage
        fields = ['id','image','camera_id','timestamp','lot_no']

class InspectionResultSerializer(serializers.ModelSerializer):
    image = InspectionImageSerializer()
    class Meta:
        model = InspectionResult
        fields = ['id','image','detected_text','verdict','confidence','model_version','created_at']

class OEMPartSerializer(serializers.ModelSerializer):
    class Meta:
        model = OEMPart
        fields = ['id','part_no','vendor','marking_patterns','datasheet_url']
