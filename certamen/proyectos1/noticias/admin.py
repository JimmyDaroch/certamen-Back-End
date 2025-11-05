from django.contrib import admin
from .models import Noticia

@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'autor', 'created', 'updated']
    search_fields = ['titulo', 'contenido', 'autor']
    list_filter = ['created', 'autor']