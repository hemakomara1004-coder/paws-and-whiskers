from django.db import models
from adoption.models import Adoption

#create your models here.
class TransportAgent(models.Model):
    id = models.AutoField(primary_key=True, name='id')
    agent_name = models.CharField(max_length=150, name='agent_name')
    phone = models.CharField(max_length=15, name='phone')
    email = models.EmailField(blank=True, name='email')
    vehicle_number = models.CharField(max_length=30, name='vehicle_number')
    vehicle_type = models.CharField(max_length=100, name='vehicle_type')
    service_area = models.TextField(name='service_area')
    city = models.CharField(max_length=100, name='city')
    is_available = models.BooleanField(default=True, name='is_available')

    def __str__(self):
        return self.agent_name


class PetTransport(models.Model):
    STATUS_CHOICES = [('Assigned', 'Assigned'), ('Pet Collected', 'Pet Collected'), ('In Transit', 'In Transit'), ('Reached Destination', 'Reached Destination'), ('Delivered', 'Delivered'), ('Cancelled', 'Cancelled')]

    id = models.AutoField(primary_key=True, name='id')
    adoption = models.ForeignKey(Adoption, on_delete=models.CASCADE, name='adoption')
    agent = models.ForeignKey(TransportAgent, on_delete=models.SET_NULL, null=True, blank=True, name='agent')
    pickup_address = models.TextField(name='pickup_address')
    pickup_date = models.DateField(name='pickup_date')
    pickup_time = models.TimeField(null=True, blank=True, name='pickup_time')
    destination_address = models.TextField(name='destination_address')
    expected_delivery_date = models.DateField(name='expected_delivery_date')
    actual_delivery_date = models.DateField(null=True, blank=True, name='actual_delivery_date')
    current_location = models.TextField(blank=True, name='current_location')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Assigned', name='status')
    special_instructions = models.TextField(blank=True, name='special_instructions')
    delivery_confirmation = models.BooleanField(default=False, name='delivery_confirmation')
    tracking_updated_at = models.DateTimeField(auto_now=True, name='tracking_updated_at')

    def __str__(self):
        return f"Transport {self.id} - {self.status}"

