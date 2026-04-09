from django.shortcuts import render
from rest_framework import viewsets
from .models import MedicalRecord
from .serializers import MedicalRecordSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.

class MedicalRecordViewSet(viewsets.ModelViewSet):
    queryset = MedicalRecord.objects.all()
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated]
