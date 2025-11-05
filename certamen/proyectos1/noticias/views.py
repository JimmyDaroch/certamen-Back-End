from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Noticia

def lista_noticias(request):
    noticias_list = Noticia.objects.all()
    paginator = Paginator(noticias_list, 10)  # 10 noticias por página
    
    page_number = request.GET.get('page')
    noticias = paginator.get_page(page_number)
    
    return render(request, 'noticias/lista.html', {'noticias': noticias})