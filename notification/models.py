from django.db import models
from user.models import User
from animal.models import Animal
from appointment.models import Appointment
# Create your models here.
class Notification(models.Model):
  id = models.AutoField(primary_key=True, name='id')
  user = models.ForeignKey(User, on_delete=models.CASCADE, name='user')
  animal = models.ForeignKey(Animal, on_delete=models.CASCADE, null=True, blank=True, name='animal')
  appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, null=True, blank=True, name='appointment')
  notification_type = models.CharField(max_length=100, name= 'notification_type')
  message = models.TextField(name='message')
  notification_date = models.DateTimeField(auto_now_add= True, name='notification_date')
  is_read = models.BooleanField(default = False, name='is_read')

  def __str__(self):
    return f"{self.user.username} - {self.notification_type}"
