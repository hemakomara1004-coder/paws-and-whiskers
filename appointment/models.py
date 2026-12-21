from django.db import models
from user.models import User
from animal.models import Animal
from doctor.models import Doctor
from service.models import Service
#create your models here.
class Appointment(models.Model):
  CANCELLED_BY_CHOICES = [('User', 'User'), ('Doctor', 'Doctor')]

  id = models.AutoField(primary_key=True, name='id')
  user = models.ForeignKey(User, on_delete=models.CASCADE, name='user')
  animal = models.ForeignKey(Animal, on_delete=models.CASCADE, name='animal')
  doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, name='doctor')
  service = models.ForeignKey(Service, on_delete=models.CASCADE, name='service')
  appointment_date = models.DateField(name='appointment_date')
  appointment_time = models.TimeField(null=True, blank=True, name='appointment_time')
  problem = models.TextField(name='problem')
  status = models.CharField(max_length=50, default='pending', name='status')
  is_online = models.BooleanField(default=False, name='is_online')
  cancellation_reason = models.TextField(blank=True, name='cancellation_reason')
  cancelled_at = models.DateTimeField(null=True, blank=True, name='cancelled_at')
  cancelled_by = models.CharField(max_length=20, choices=CANCELLED_BY_CHOICES, blank=True, default='', name='cancelled_by')

  def __str__(self):
    return f"{self.animal.animal_name} - {self.appointment_date}"
