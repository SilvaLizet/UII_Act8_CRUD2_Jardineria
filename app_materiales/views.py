# app_materiales/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Material

# ==================================
# 1. LISTAR / READ ALL (index)
# ==================================
def index_materiales(request):
    """Muestra la lista de todos los materiales."""
    materiales = Material.objects.all()
    # 👈 Nota el nombre de la plantilla
    return render(request, 'materiales/listar_materiales.html', {'materiales': materiales})

# ==================================
# 2. AGREGAR / CREATE
# ==================================
def agregar_material(request):
    """Maneja la creación de un nuevo material."""
    if request.method == 'POST':
        Material.objects.create(
            nombre_material = request.POST['nombre_material'],
            tipo = request.POST['tipo'],
            cantidad_stock = request.POST['cantidad_stock'],
            precio_unitario = request.POST['precio_unitario'],
            proveedor = request.POST['proveedor']
        )
        return redirect('materiales_inicio') 
        
    return render(request, 'materiales/agregar_material.html')

# ==================================
# 3. EDITAR / UPDATE
# ==================================
def editar_material(request, id):
    """Maneja la edición de un material existente."""
    material = get_object_or_404(Material, id=id) 
    
    if request.method == 'POST':
        material.nombre_material = request.POST['nombre_material']
        material.tipo = request.POST['tipo']
        material.cantidad_stock = request.POST['cantidad_stock']
        material.precio_unitario = request.POST['precio_unitario']
        material.proveedor = request.POST['proveedor']
        material.save() 
        
        return redirect('materiales_inicio')
    
    return render(request, 'materiales/editar_material.html', {'material': material})

# ==================================
# 4. BORRAR / DELETE
# ==================================
def borrar_material(request, id):
    """Maneja la eliminación de un material."""
    material = get_object_or_404(Material, id=id)
    if request.method == 'POST':
        material.delete()
        return redirect('materiales_inicio')
        
    return render(request, 'materiales/borrar_material.html', {'material': material})