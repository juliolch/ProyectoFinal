from django.urls import path
from . import views
urlpatterns=[
    path('clientes/',views.ClienteList.as_view(), name='DetallesCliente'),
    path('clientes/<int:pk>/',views.ClienteDetail.as_view(), name='listaCliente'),
    path('membresia/',views.MembresiaList.as_view(), name='DetallesCliente'),
    path('membresia/<int:pk>/',views.MembresiaDetail.as_view(), name='listaCliente'),
    path('nivel/',views.NivelList.as_view(), name='DetallesCliente'),
    path('nivel/<int:pk>/',views.NivelDetail.as_view(), name='listaCliente'),
    path('periodo/',views.PeriodoList.as_view(), name='DetallesCliente'),
    path('periodo/<int:pk>/',views.PeriodoDetail.as_view(), name='listaCliente'),
    path('compra/',views.CompraList.as_view(), name='DetallesCliente'),
    path('compra/<int:pk>/',views.CompraDetail.as_view(), name='listaCliente'),
    path('detalle/',views.DetalleList.as_view(), name='DetallesCliente'),
    path('detalle/<int:pk>/',views.DetalleDetail.as_view(), name='listaCliente'),
    path('Marca/',views.Marcalist.as_view(), name='DetallesCliente'),
    path('Marca/<int:pk>/',views.MarcaDetail.as_view(), name='listaCliente'),
    path('tipo/',views.Tipolist.as_view(), name='DetallesCliente'),
    path('tipo/<int:pk>/',views.TipoDetail.as_view(), name='listaCliente'),
    path('tienda/',views.TiendaList.as_view(), name='DetallesCliente'),
    path('tienda/<int:pk>/',views.TiendaDetail.as_view(), name='listaCliente')
]