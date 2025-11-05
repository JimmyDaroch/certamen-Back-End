from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from .forms import ContactForm


def home(request: HttpRequest) -> HttpResponse:
    return render(request, "core/home.html")


def q_somos(request: HttpRequest) -> HttpResponse:
    return render(request, "core/qSomos.html")


def faq(request: HttpRequest) -> HttpResponse:
    return render(request, "core/faq.html")


def galeria(request: HttpRequest) -> HttpResponse:
    return render(request, "core/galeria.html")


def contact(request: HttpRequest) -> HttpResponse:
    """
    Formulario de contacto con patrón PRG (Post/Redirect/Get) y mensajes flash.
    Renderiza 'core/contacto.html'.
    """
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Si quieres guardar en BD, descomenta:
            # form.save()
            messages.success(
                request,
                "Se ha enviado exitosamente su mensaje. ¡Estaremos pendientes de su mensaje!"
            )
            # Redirección por nombre de URL (asegúrate de tener name='contact' en core/urls.py)
            return redirect("core:contact")
        else:
            messages.error(request, "Por favor corrige los errores del formulario.")
    else:
        form = ContactForm()

    return render(request, "core/contacto.html", {"form": form})


def preview_404(request: HttpRequest) -> HttpResponse:
    """
    Vista para previsualizar la página 404 con DEBUG=True.
    Úsala en core/urls.py con: path("preview-404/", views.preview_404, name="preview_404")
    """
    return render(request, "core/404.html", status=404)


def custom_404(request: HttpRequest, exception) -> HttpResponse:
    """
    Handler oficial 404 (se usa con DEBUG=False).
    Configura en el urls.py del proyecto:
        handler404 = "core.views.custom_404"
    """
    return render(request, "core/404.html", status=404)
