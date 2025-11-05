from django.core.paginator import Paginator
from django.shortcuts import render
from .models import Producto, Categoria, Proveedor

def lista_productos(request):
    productos_list = Producto.objects.select_related('categoria', 'proveedor').all()

    # Filters via query params: ?categoria=1, ?proveedor=2, ?min_price=10, ?max_price=100
    categoria = request.GET.get('categoria')
    proveedor = request.GET.get('proveedor')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    if categoria:
        productos_list = productos_list.filter(categoria_id=categoria)
    if proveedor:
        productos_list = productos_list.filter(proveedor_id=proveedor)
    if min_price:
        try:
            productos_list = productos_list.filter(precio__gte=float(min_price))
        except ValueError:
            pass
    if max_price:
        try:
            productos_list = productos_list.filter(precio__lte=float(max_price))
        except ValueError:
            pass

    paginator = Paginator(productos_list, 10)  # 10 productos por página
    page_number = request.GET.get('page')
    productos = paginator.get_page(page_number)

    categorias = Categoria.objects.all()
    proveedores = Proveedor.objects.all()

    return render(request, 'productos/lista.html', {
        'productos': productos,
        'categorias': categorias,
        'proveedores': proveedores,
    })