from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_autos),
    path('agregar/', views.agregar_auto),
]