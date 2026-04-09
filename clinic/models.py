from django.db import models

# Create your models here.

class MedicalRecord(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    diagnosis = models.TextField()
    treatment = models.TextField()
    date = models.DateField()

    def __str__(self):
        return f"{self.student.name} - {self.date}"
