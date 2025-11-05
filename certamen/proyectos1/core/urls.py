from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("quienes-somos/", views.q_somos, name="q_somos"),
    path("faq/", views.faq, name="faq"),
    path("galeria/", views.galeria, name="galeria"),
    path("contacto/", views.contact, name="contact"),
    path("preview-404/", views.preview_404, name="preview_404"),  # opcional
]
