from django.db import models
from user.models import User
from animal.models import Animal
from doctor.models import Doctor
from service.models import Service
# Create your models here.
class Appointment(models.Model):
  id = models.AutoField(primary_key=True, name='id')
  user = models.ForeignKey(User, on_delete=models.CASCADE, name='user')
  animal = models.ForeignKey(Animal, on_delete=models.CASCADE, name='animal')
  doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, name = 'doctor')
  service = models.ForeignKey(Service, on_delete=models.CASCADE, name='service')
  appointment_date = models.DateField(name='appointment_date')
  appointment_time = models.TimeField( null=True, blank=True, name='appointment_time')
  problem = models.TextField(name='problem')
  status = models.CharField(max_length=50, default= 'pending', name='status')
  is_online = models.BooleanField(default=False, name='is_online')

  def __str__(self):
    return f"{self.animal.animal_name} - {self.appointment_date}"
