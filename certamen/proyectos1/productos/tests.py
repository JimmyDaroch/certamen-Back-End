from django.test import TestCase
from django.urls import reverse
from .models import Categoria, Proveedor, Producto


class ProductosFilterTests(TestCase):
    def setUp(self):
        self.cat1 = Categoria.objects.create(nombre='Frutas')
        self.cat2 = Categoria.objects.create(nombre='Verduras')
        self.pr1 = Proveedor.objects.create(nombre='Proveedor A')
        self.pr2 = Proveedor.objects.create(nombre='Proveedor B')

        Produto1 = Producto.objects.create(
            nombre='Manzana', descripcion='Rica', precio=1000, categoria=self.cat1, proveedor=self.pr1
        )
        Produto2 = Producto.objects.create(
            nombre='Lechuga', descripcion='Verde', precio=500, categoria=self.cat2, proveedor=self.pr2
        )

    def test_filter_by_categoria(self):
        url = reverse('productos:lista')
        resp = self.client.get(url, {'categoria': self.cat1.id})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Manzana')
        self.assertNotContains(resp, 'Lechuga')

    def test_filter_by_proveedor(self):
        url = reverse('productos:lista')
        resp = self.client.get(url, {'proveedor': self.pr2.id})
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Lechuga')
        self.assertNotContains(resp, 'Manzana')

    def test_pagination_preserves_params(self):
        # Create many products under same category/provider to force pagination
        cat = Categoria.objects.create(nombre='TestCat')
        pr = Proveedor.objects.create(nombre='TestProv')
        for i in range(15):
            Producto.objects.create(nombre=f'P{i}', descripcion='x', precio=10 + i, categoria=cat, proveedor=pr)

        url = reverse('productos:lista')
        resp = self.client.get(url, {'categoria': cat.id, 'page': 2})
        self.assertEqual(resp.status_code, 200)
        content = resp.content.decode('utf-8')
        # Assert that pagination links retain the categoria parameter
        self.assertIn('categoria=', content)
from django.test import TestCase

# Create your tests here.
