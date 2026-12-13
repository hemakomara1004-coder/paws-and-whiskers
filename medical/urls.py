from django.urls import path
from . import views

urlpatterns = [
    path('', views.medical_list, name='medical_list'),
    path('<int:pk>/', views.medical_detail, name='medical_detail'),
]