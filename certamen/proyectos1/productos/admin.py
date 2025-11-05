from django.contrib import admin
from .models import Producto, Categoria, Proveedor


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre']
    search_fields = ['nombre']


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'contacto']
    search_fields = ['nombre', 'contacto']


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    # At least 5 customized parameters for the admin
    list_display = ['nombre', 'slug', 'precio', 'categoria', 'proveedor', 'created']
    search_fields = ['nombre', 'descripcion']
    list_filter = ['categoria', 'proveedor', 'created']
    ordering = ['-created']
    list_per_page = 20
    readonly_fields = ['created', 'updated']
    prepopulated_fields = {'slug': ('nombre',)}
    fieldsets = (
        (None, {'fields': ('nombre', 'slug', 'descripcion')}),
        ('Relaciones', {'fields': ('categoria', 'proveedor')}),
        ('Precios y fechas', {'fields': ('precio', 'imagen', 'created', 'updated')}),
    )