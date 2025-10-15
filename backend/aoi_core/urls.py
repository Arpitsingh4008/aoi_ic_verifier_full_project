from django.urls import path
from .views import InspectAPIView, OEMPartViewSet
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r'oem', OEMPartViewSet, basename='oem')
urlpatterns = router.urls + [
    path('inspect/', InspectAPIView.as_view(), name='inspect')
]
