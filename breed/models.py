from django.db import models

# Create your models here.
class Breed(models.Model):
  id = models.AutoField(primary_key=True, name = 'id')
  breed_name = models.CharField(max_length = 100, name='breed_name')
  animal_type = models.CharField(max_length=50, name='animal_type')
  description = models.TextField(name = 'description')
  avg_weight = models.FloatField(name = 'avg_weight')
  care_level = models.CharField(max_length=100, name = 'care_level')
  grooming_needs = models.CharField(max_length = 200, name = 'grooming_needs')
  common_health_needs = models.CharField(max_length=200, name = 'common_health_issues')
  special_care = models.TextField(name = 'special_care')
  is_active = models.BooleanField(default=True, name = 'is_active')

  def __str__(self):
    return self.breed_name
