from django.db import models

# Create your models here.
class Doctor(models.Model):
   id = models.AutoField(primary_key = True, name = 'id')
   doctor_name = models.CharField(max_length=100, name='doctor_name')
   email = models.EmailField(unique=True, name='email')
   phone = models.CharField(max_length=50, name = 'phone')
   license_number = models.CharField(max_length=100, unique=True, name='license_number')
   specialization = models.CharField(max_length=100, name='specialization')
   pet_type = models.CharField(max_length=100, name='pet_type')
   clinic_name = models.CharField(max_length=100, name='clinic_name')
   is_verified = models.BooleanField(default=False, name='is_verified')
   is_active = models.BooleanField(default=True, name='is_active')

   def __str__(self):
        return self.doctor_name
