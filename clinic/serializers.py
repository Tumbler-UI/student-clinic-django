from rest_framework import serializers
from .models import MedicalRecord
from students.serializers import StudentSerializer

class MedicalRecordSerializer(serializers.ModelSerializer):
    student_details = StudentSerializer(source='student', read_only=True)
    
    
    class Meta:
        model = MedicalRecord
        fields = ('id', 'student', 'student_details', 'diagnosis', 'treatment', 'date')