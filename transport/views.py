from rest_framework import viewsets
from .models import TransportAgent, PetTransport
from .serializers import TransportAgentSerializer, PetTransportSerializer

class TransportAgentViewSet(viewsets.ModelViewSet):
    queryset = TransportAgent.objects.all()
    serializer_class = TransportAgentSerializer


class PetTransportViewSet(viewsets.ModelViewSet):
    queryset = PetTransport.objects.all()
    serializer_class = PetTransportSerializer
