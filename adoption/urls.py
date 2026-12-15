from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AdoptionViewSet, AdoptionHealthViewSet, AdoptionApplicationViewSet, AdoptionDocumentViewSet, AdoptionFollowUpViewSet

#create a router and register our viewsets with it.
router = DefaultRouter()
router.register('adoption', AdoptionViewSet)
router.register('health', AdoptionHealthViewSet)
router.register('application', AdoptionApplicationViewSet)
router.register('document', AdoptionDocumentViewSet)
router.register('followup', AdoptionFollowUpViewSet)


urlpatterns = [
    path('', include(router.urls)),
]