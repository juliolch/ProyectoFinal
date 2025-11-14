from django.contrib import admin
from .models import Cliente,Membresia,Membresia_Nivel,Periodo,Compra,Detalle_compra,Tienda,Marca,Tipo_producto

admin.site.register(Cliente)
admin.site.register(Membresia)
admin.site.register(Membresia_Nivel)
admin.site.register(Periodo)
admin.site.register(Compra)
admin.site.register(Detalle_compra)
admin.site.register(Tienda)
admin.site.register(Marca)
admin.site.register(Tipo_producto)
# Register your models here.
