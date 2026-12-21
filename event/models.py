from django.db import models
from user.models import User
from doctor.models import Doctor

class Event(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')]
    CANCELLED_BY_CHOICES = [('User', 'User'), ('Doctor', 'Doctor')]

    id = models.AutoField(primary_key=True, name='id')
    customer = models.ForeignKey(User, on_delete=models.CASCADE, name='customer_id')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, name='doctor_id')
    appointment_date = models.DateField(name='appointment_date')
    appointment_time = models.TimeField(name='appointment_time')
    reason = models.TextField(blank=True, name='reason')
    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default='Pending', name='status')
    is_online = models.BooleanField(default=False, name='is_online')
    created_at = models.DateTimeField(auto_now_add=True, name='created_at')
    updated_at = models.DateTimeField(auto_now=True, name='updated_at')
    cancellation_reason = models.TextField(blank=True, name='cancellation_reason')
    cancelled_at = models.DateTimeField(null=True, blank=True, name='cancelled_at')
    cancelled_by = models.CharField(max_length=20, choices=CANCELLED_BY_CHOICES, blank=True, name='cancelled_by')

    def __str__(self):
        return f"{self.appointment_date} - {self.appointment_time}"
