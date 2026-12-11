from django.db import models
from doctor.models import Doctor
# Create your models here.
class Service(models.Model):
  id = models.AutoField(primary_key=True, name='id')
  service_name = models.TextField(max_length=100,name='service_name')
  description = models.CharField(max_length=100, name='description')
  price = models.FloatField(name='price')
  duration = models.IntegerField(name='duration')
  doctors = models.ManyToManyField(Doctor, name='doctors', blank=True)
  is_active = models.BooleanField(default=True, name='is_active')

  def __str__(self):
      return self.service_name