from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('coleccion/', views.coleccion, name='coleccion'),
    path('nosotros/', views.nosotros, name='nosotros'),
]