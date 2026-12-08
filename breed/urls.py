from django.urls import path
from . import views

urlpatterns = [
    path('', views.breed_list, name='breed_list'),
    path('<int:pk>/', views.breed_detail, name='breed_detail'),
]