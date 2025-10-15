# app_materiales/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # READ (Listar Materiales)
    path('', views.index_materiales, name='materiales_inicio'), 
    
    # CREATE (Agregar Material)
    path('agregar/', views.agregar_material, name='agregar_material'), 
    
    # UPDATE (Editar Material)
    path('editar/<int:id>/', views.editar_material, name='editar_material'),
    
    # DELETE (Borrar Material)
    path('borrar/<int:id>/', views.borrar_material, name='borrar_material'),
]