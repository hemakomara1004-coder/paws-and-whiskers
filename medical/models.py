from django.db import models
from animal.models import Animal
from doctor.models import Doctor
from appointment.models import Appointment
# Create your models here.

class MedicalRecord(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, name='animal')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, name='doctor')
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, name='appointment')
    diagnosis = models.TextField(name='diagnosis')
    prescription = models.TextField(name='prescription')
    notes = models.TextField(name='notes')
    follow_up_date = models.DateField(null=True, blank=True, name='follow_up_date')
    record_date = models.DateField(auto_now_add=True, name='record_date')

    def __str__(self):
        return f"{self.animal.animal_name} - {self.record_date}"
