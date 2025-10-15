# app_materiales/admin.py

from django.contrib import admin
from .models import Material # 1. Importa el modelo Material

# 2. Registra el modelo en el sitio de administración
admin.site.register(Material)