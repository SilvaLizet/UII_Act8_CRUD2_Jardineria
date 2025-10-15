# app_materiales/models.py

from django.db import models

class Material(models.Model):
    # Django automáticamente crea el campo ID (id_material)
    nombre_material = models.CharField(max_length=100)
    tipo = models.CharField(max_length=50) # Ejemplo: "Fertilizante", "Herramienta", "Insumo"
    cantidad_stock = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    proveedor = models.CharField(max_length=150)

    class Meta:
        verbose_name = "Material"
        verbose_name_plural = "Materiales"

    def __str__(self):
        return self.nombre_material