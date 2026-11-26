from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet)
router.register(r'productos', views.ProductoViewSet)
router.register(r'clientes', views.ClienteViewSet)
router.register(r'pedidos', views.PedidoViewSet)
router.register(r'detalles', views.DetallePedidoViewSet)

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('buscar/', views.buscar, name='buscar'),
    path('api/', include(router.urls)),

    # Categorías
    path('categorias/', views.CategoriaList.as_view(), name='categoria_list'),
    path('categorias/nuevo/', views.CategoriaCreate.as_view(), name='categoria_create'),
    path('categorias/<int:pk>/', views.CategoriaDetail.as_view(), name='categoria_detail'),
    path('categorias/<int:pk>/editar/', views.CategoriaUpdate.as_view(), name='categoria_update'),
    path('categorias/<int:pk>/eliminar/', views.CategoriaDelete.as_view(), name='categoria_delete'),

    # Productos
    path('productos/', views.ProductoList.as_view(), name='producto_list'),
    path('productos/nuevo/', views.ProductoCreate.as_view(), name='producto_create'),
    path('productos/<int:pk>/', views.ProductoDetail.as_view(), name='producto_detail'),
    path('productos/<int:pk>/editar/', views.ProductoUpdate.as_view(), name='producto_update'),
    path('productos/<int:pk>/eliminar/', views.ProductoDelete.as_view(), name='producto_delete'),

    # Clientes
    path('clientes/', views.ClienteList.as_view(), name='cliente_list'),
    path('clientes/nuevo/', views.ClienteCreate.as_view(), name='cliente_create'),
    path('clientes/<int:pk>/', views.ClienteDetail.as_view(), name='cliente_detail'),
    path('clientes/<int:pk>/editar/', views.ClienteUpdate.as_view(), name='cliente_update'),
    path('clientes/<int:pk>/eliminar/', views.ClienteDelete.as_view(), name='cliente_delete'),

    # Pedidos
    path('pedidos/', views.PedidoList.as_view(), name='pedido_list'),
    path('pedidos/nuevo/', views.PedidoCreate.as_view(), name='pedido_create'),
    path('pedidos/<int:pk>/', views.PedidoDetail.as_view(), name='pedido_detail'),
    path('pedidos/<int:pk>/editar/', views.PedidoUpdate.as_view(), name='pedido_update'),
    path('pedidos/<int:pk>/eliminar/', views.PedidoDelete.as_view(), name='pedido_delete'),

    # Detalles de pedido
    path('detalles-pedido/', views.DetallePedidoList.as_view(), name='detallepedido_list'),
    path('detalles-pedido/nuevo/', views.DetallePedidoCreate.as_view(), name='detallepedido_create'),
    path('detalles-pedido/<int:pk>/', views.DetallePedidoDetail.as_view(), name='detallepedido_detail'),
    path('detalles-pedido/<int:pk>/editar/', views.DetallePedidoUpdate.as_view(), name='detallepedido_update'),
    path('detalles-pedido/<int:pk>/eliminar/', views.DetallePedidoDelete.as_view(), name='detallepedido_delete'),
]