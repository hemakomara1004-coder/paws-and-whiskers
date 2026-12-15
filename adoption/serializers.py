from rest_framework import serializers
from .models import Adoption, AdoptionHealth, AdoptionApplication, AdoptionDocument, AdoptionFollowUp


class AdoptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Adoption
        fields = '__all__'


class AdoptionHealthSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdoptionHealth
        fields = '__all__'


class AdoptionApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdoptionApplication
        fields = '__all__'


class AdoptionDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdoptionDocument
        fields = '__all__'


class AdoptionFollowUpSerializer(serializers.ModelSerializer):
    class Meta:
        model = AdoptionFollowUp
        fields = '__all__'