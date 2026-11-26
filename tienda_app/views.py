from django.shortcuts import render
from django.urls import reverse
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from rest_framework import viewsets

from .models import Categoria, Producto, Cliente, Pedido, DetallePedido
from .forms import (
    CategoriaForm,
    ProductoForm,
    ClienteForm,
    PedidoForm,
    DetallePedidoForm,
)
from .serializers import (
    CategoriaSerializer,
    ProductoSerializer,
    ClienteSerializer,
    PedidoSerializer,
    DetallePedidoSerializer,
)

# Simulamos productos, no tenemos base de datos conectada
PRODUCTOS = {
    "notebook": "Notebook",
    "mouse": "Mouse",
    "teclado": "Teclado",
    
}


def inicio(request):
    return render(request, 'tienda_app/inicio.html')


def buscar(request):
    nombre = request.GET.get('nombre', '').lower().strip()
    producto = PRODUCTOS.get(nombre)

    if producto:
        return render(request, 'tienda_app/resultado.html', {'nombre': nombre, 'producto': producto})

    return render(request, 'tienda_app/no_encontrado.html', {'nombre': nombre}, status=404)


def pagina_no_encontrada(request, exception):
    return render(request, 'tienda_app/no_encontrado.html', {'nombre': request.path}, status=404)


# ---------------------------------------------------------------
# API REST (Evaluación 2)
# ---------------------------------------------------------------

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class PedidoViewSet(viewsets.ModelViewSet):
    queryset = Pedido.objects.all()
    serializer_class = PedidoSerializer


class DetallePedidoViewSet(viewsets.ModelViewSet):
    queryset = DetallePedido.objects.all()
    serializer_class = DetallePedidoSerializer


# ---------------------------------------------------------------
# CRUD web con vistas basadas en clases (Evaluación 3)
# ---------------------------------------------------------------

class ContextoMixin:
    prefijo = ""
    titulo = ""

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["prefijo"] = self.prefijo
        contexto["titulo"] = self.titulo
        return contexto


class VolverALista:
    def get_success_url(self):
        return reverse(f"{self.prefijo}_list")


class BaseList(ContextoMixin, ListView):
    template_name = "tienda_app/lista.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        campos = self.model._meta.fields
        contexto["columnas"] = [c.verbose_name.capitalize() for c in campos]
        contexto["filas"] = [
            (obj, [getattr(obj, c.name) for c in campos])
            for obj in contexto["object_list"]
        ]
        return contexto


class BaseDetail(ContextoMixin, DetailView):
    template_name = "tienda_app/detalle.html"

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        campos = self.model._meta.fields
        contexto["datos"] = [
            (c.verbose_name.capitalize(), getattr(self.object, c.name))
            for c in campos
        ]
        return contexto


class BaseCreate(ContextoMixin, VolverALista, CreateView):
    template_name = "tienda_app/formulario.html"


class BaseUpdate(ContextoMixin, VolverALista, UpdateView):
    template_name = "tienda_app/formulario.html"


class BaseDelete(ContextoMixin, VolverALista, DeleteView):
    template_name = "tienda_app/confirmar_eliminar.html"


# --- Categoria ---

class CategoriaList(BaseList):
    model = Categoria
    prefijo = "categoria"
    titulo = "Categorías"


class CategoriaDetail(BaseDetail):
    model = Categoria
    prefijo = "categoria"
    titulo = "Categoría"


class CategoriaCreate(BaseCreate):
    model = Categoria
    form_class = CategoriaForm
    prefijo = "categoria"
    titulo = "Nueva categoría"


class CategoriaUpdate(BaseUpdate):
    model = Categoria
    form_class = CategoriaForm
    prefijo = "categoria"
    titulo = "Editar categoría"


class CategoriaDelete(BaseDelete):
    model = Categoria
    prefijo = "categoria"
    titulo = "Eliminar categoría"


# --- Producto ---

class ProductoList(BaseList):
    model = Producto
    prefijo = "producto"
    titulo = "Productos"


class ProductoDetail(BaseDetail):
    model = Producto
    prefijo = "producto"
    titulo = "Producto"


class ProductoCreate(BaseCreate):
    model = Producto
    form_class = ProductoForm
    prefijo = "producto"
    titulo = "Nuevo producto"


class ProductoUpdate(BaseUpdate):
    model = Producto
    form_class = ProductoForm
    prefijo = "producto"
    titulo = "Editar producto"


class ProductoDelete(BaseDelete):
    model = Producto
    prefijo = "producto"
    titulo = "Eliminar producto"


# --- Cliente ---

class ClienteList(BaseList):
    model = Cliente
    prefijo = "cliente"
    titulo = "Clientes"


class ClienteDetail(BaseDetail):
    model = Cliente
    prefijo = "cliente"
    titulo = "Cliente"


class ClienteCreate(BaseCreate):
    model = Cliente
    form_class = ClienteForm
    prefijo = "cliente"
    titulo = "Nuevo cliente"


class ClienteUpdate(BaseUpdate):
    model = Cliente
    form_class = ClienteForm
    prefijo = "cliente"
    titulo = "Editar cliente"


class ClienteDelete(BaseDelete):
    model = Cliente
    prefijo = "cliente"
    titulo = "Eliminar cliente"


# --- Pedido ---

class PedidoList(BaseList):
    model = Pedido
    prefijo = "pedido"
    titulo = "Pedidos"


class PedidoDetail(BaseDetail):
    model = Pedido
    prefijo = "pedido"
    titulo = "Pedido"


class PedidoCreate(BaseCreate):
    model = Pedido
    form_class = PedidoForm
    prefijo = "pedido"
    titulo = "Nuevo pedido"


class PedidoUpdate(BaseUpdate):
    model = Pedido
    form_class = PedidoForm
    prefijo = "pedido"
    titulo = "Editar pedido"


class PedidoDelete(BaseDelete):
    model = Pedido
    prefijo = "pedido"
    titulo = "Eliminar pedido"


# --- DetallePedido ---

class DetallePedidoList(BaseList):
    model = DetallePedido
    prefijo = "detallepedido"
    titulo = "Detalles de pedido"


class DetallePedidoDetail(BaseDetail):
    model = DetallePedido
    prefijo = "detallepedido"
    titulo = "Detalle de pedido"


class DetallePedidoCreate(BaseCreate):
    model = DetallePedido
    form_class = DetallePedidoForm
    prefijo = "detallepedido"
    titulo = "Nuevo detalle de pedido"


class DetallePedidoUpdate(BaseUpdate):
    model = DetallePedido
    form_class = DetallePedidoForm
    prefijo = "detallepedido"
    titulo = "Editar detalle de pedido"


class DetallePedidoDelete(BaseDelete):
    model = DetallePedido
    prefijo = "detallepedido"
    titulo = "Eliminar detalle de pedido"