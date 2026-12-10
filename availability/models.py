from django.db import models
from doctor.models import Doctor
# Create your models here.
class Availability(models.Model):
  id = models.AutoField(primary_key=True, name = 'id')
  doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, name='doctor')
  available_date = models.DateField(name='available_date')
  start_time = models.TimeField(name='start_time')
  end_time = models.TimeField(name='end_time')
  is_available = models.BooleanField(default=True, name='is_available')
  is_online = models.BooleanField(default=False, name='is_online')

  def __str__(self):
    return f"{self.doctor.doctor_name} - {self.available_date}"
