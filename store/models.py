from django.db import models

# Create your models here.

METODO_PAGO = (
    ('Efectivo', 'Efectivo'),
    ('Pago_movil', 'Pago movil'),
    ('Trajeta', 'Tarjeta'),
    ('Zelle', 'Zelle'),
    ('Binance','Binance')
)

OFICINA = (
    ('Pam_Import Miami', 'Pam Import Miami'),
    ('Pam_Cargo', 'Pam Cargo')
)

class Membresia(models.Model):
    nombre = models.CharField(max_length=200)
    departamento = models.CharField(max_length=200,choices=OFICINA,default='Pam Import Miami')
    descripcion = models.CharField(blank=True)

    def __str__(self):
        return self.nombre

class Membresia_Nivel(models.Model):
    Indice = models.IntegerField()
    Membresia_ID = models.ForeignKey(Membresia,on_delete=models.CASCADE)
    Monto_minimo = models.DecimalField(max_digits=10, decimal_places=2)
    Monto_maximo = models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    Comision = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.Membresia_ID.nombre} - Nivel {self.Indice}"

class Cliente(models.Model):
    foto = models.ImageField( blank=True)
    nombres = models.CharField(max_length=200)
    apellidos = models.CharField(max_length=200)
    rut = models.CharField(max_length=200)
    telefono = models.CharField(max_length=200, blank=True)
    pais = models.CharField(max_length=200, blank=True)
    estado = models.CharField(max_length=200, blank=True)
    direccion = models.CharField(max_length=200)
    codigo_postal = models.CharField(max_length=200)
    compania = models.CharField(max_length=200,blank=True)
    compania_rut = models.CharField(max_length=200,blank=True)
    email = models.EmailField(max_length=200)
    mebresia_ID = models.ForeignKey(Membresia,on_delete=models.CASCADE,default=1)
    comision = models.DecimalField(max_digits=10, decimal_places=2,default=0, blank=True)
    metodo_pago_ID = models.CharField(max_length=20, choices=METODO_PAGO, default='Pago movil')
    
    def __str__(self):
        return f"{self.nombres} {self.apellidos}"
    
ESTATUS_PERIODO = (
    ('abierto', 'Abierto'),
    ('cerrado', 'Cerrado'),
    ('pagado', 'Pagado'),
    ('parcialmente_pagado', 'Parcialmente pagado'),
)

TIPO_COMPRA = (
    ('presencial', 'Presencial'),
    ('online', 'Online'),
    ('asistida', 'Asistida')
)

DEPARTAMENTO = (
    ('damas', 'Damas'),
    ('caballeros', 'Caballeros'),
    ('ninos', 'Ninos'),
    ('hogar', 'Hogar')
)

class Marca(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.CharField(max_length=200,blank=True)

    def __str__(self):
        return self.nombre

class Tienda(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.CharField(max_length=200,blank=True)

    def __str__(self):
        return self.nombre

class Tipo_producto(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.CharField(max_length=200,blank=True)

    def __str__(self):
        return self.nombre

class Periodo(models.Model):
    numero_periodo = models.CharField(max_length=200) 
    fecha_inicio = models.DateField(max_length=200)
    fecha_final = models.DateField(max_length=200)
    cliente_ID = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='cliente', max_length=200,default=1)
    estatus = models.CharField(max_length=200,choices=ESTATUS_PERIODO,default='Abierto')

    def __str__(self):
        return self.numero_periodo
    
class Compra(models.Model):
    periodo_ID = models.ForeignKey(Periodo, on_delete=models.CASCADE, related_name='periodo', max_length=200) 
    invoice_code = models.CharField(max_length=200) 
    numero_items = models.IntegerField() 
    fecha_compra = models.DateField(max_length=200)
    tienda_ID = models.ForeignKey(Tienda,on_delete=models.CASCADE, related_name='tienda',max_length=200,default=1)
    tipo_compra = models.CharField(max_length=200,choices=TIPO_COMPRA,default="Presencial")


    def __str__(self):
        return self.invoice_code

class Detalle_compra(models.Model):
    compra_ID = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name='compra', max_length=200) 
    producto_code = models.CharField(max_length=200) 
    nombre = models.CharField(max_length=200) 
    tipo_produto_ID = models.ForeignKey(Tipo_producto,on_delete=models.CASCADE,related_name='tipo_de_producto',max_length=200,default=1)
    marca_ID = models.ForeignKey(Marca,on_delete=models.CASCADE,related_name='marca',max_length=200,default=1)
    departamento = models.CharField(max_length=200, choices=DEPARTAMENTO,default='Hogar')
    sku = models.CharField(max_length=200,blank=True) 
    talla = models.CharField(max_length=200,blank=True) 
    color = models.CharField(max_length=200,blank=True) 
    peso = models.CharField(max_length=200,blank=True)
    cantidad = models.CharField(max_length=200) 
    precio = models.CharField(max_length=200) 
    def __str__(self):
        return self.producto_code    