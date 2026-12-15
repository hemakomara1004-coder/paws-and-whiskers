from rest_framework import viewsets
from .models import Adoption, AdoptionHealth, AdoptionApplication, AdoptionDocument, AdoptionFollowUp
from .serializers import AdoptionSerializer, AdoptionHealthSerializer, AdoptionApplicationSerializer, AdoptionDocumentSerializer, AdoptionFollowUpSerializer


class AdoptionViewSet(viewsets.ModelViewSet):
    queryset = Adoption.objects.all()
    serializer_class = AdoptionSerializer


class AdoptionHealthViewSet(viewsets.ModelViewSet):
    queryset = AdoptionHealth.objects.all()
    serializer_class = AdoptionHealthSerializer


class AdoptionApplicationViewSet(viewsets.ModelViewSet):
    queryset = AdoptionApplication.objects.all()
    serializer_class = AdoptionApplicationSerializer


class AdoptionDocumentViewSet(viewsets.ModelViewSet):
    queryset = AdoptionDocument.objects.all()
    serializer_class = AdoptionDocumentSerializer


class AdoptionFollowUpViewSet(viewsets.ModelViewSet):
    queryset = AdoptionFollowUp.objects.all()
    serializer_class = AdoptionFollowUpSerializer