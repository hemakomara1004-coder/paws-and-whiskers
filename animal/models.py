from django.db import models

# Create your models here.

class Animal(models.Model):
    animal_name = models.CharField(max_length=100)
    animal_type = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=50)
    weight = models.FloatField()
    owner_name = models.CharField(max_length=100)
    dob = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.animal_name