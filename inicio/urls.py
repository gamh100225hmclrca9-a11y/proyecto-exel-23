from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("subir-excel/", views.subir_excel, name="subir_excel"),
    path("descargar-excel/", views.descargar_excel, name="descargar_excel"),
]
