from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, viewsets
from .serializers import InspectionImageSerializer, InspectionResultSerializer, OEMPartSerializer
from .models import InspectionImage, InspectionResult, OEMPart
from django.conf import settings
from .tasks import run_inspection_task

class InspectAPIView(APIView):
    """Upload image and run inspection asynchronously (returns job id)."""
    def post(self, request):
        ser = InspectionImageSerializer(data=request.data)
        if ser.is_valid():
            img = ser.save()
            # enqueue task
            task = run_inspection_task.delay(img.id)
            return Response({'job_id': task.id, 'inspection_id': img.id}, status=status.HTTP_202_ACCEPTED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

class OEMPartViewSet(viewsets.ModelViewSet):
    queryset = OEMPart.objects.all()
    serializer_class = OEMPartSerializer
