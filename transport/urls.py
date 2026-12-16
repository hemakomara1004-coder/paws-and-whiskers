from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransportAgentViewSet, PetTransportViewSet

router = DefaultRouter()
router.register('agent', TransportAgentViewSet)
router.register('transport', PetTransportViewSet)

urlpatterns = [
    path('', include(router.urls)),
]