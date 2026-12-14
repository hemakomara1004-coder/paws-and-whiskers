from django.db import models

# Create your models here.
class Clinic(models.Model):
  id = models.AutoField(primary_key= True, name = 'id')
  clinic_name = models.CharField(max_length=300, name='clinic_name')
  address = models.TextField(name='address')
  city = models.CharField(max_length=100, name='city')
  phone = models.CharField(max_length=50, name='phone')
  opening_time = models.TimeField(name='opening_time')
  closing_time = models.TimeField(name='closing_time')
  is_open = models.BooleanField(default=True, name='is_open')
  is_active = models.BooleanField(default=True, name='is_active')

  def __str__(self):
    return self.clinic_name
