from rest_framework import serializers
from .models import TransportAgent, PetTransport

class TransportAgentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TransportAgent
        fields = '__all__'

class PetTransportSerializer(serializers.ModelSerializer):
    class Meta:
        model = PetTransport
        fields = '__all__'