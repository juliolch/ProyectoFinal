
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status 
from .serializer import ClienteSerializer,MembresiaSerializer,NivelSerializer,PeriodoSerializer,CompraSerializer,DetalleSerializer,MarcaSerializer,TipoSerializer,TiendaSerializer
from .models import Cliente,Membresia,Membresia_Nivel,Periodo,Compra,Detalle_compra,Marca,Tipo_producto,Tienda
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.permissions import IsAuthenticated


from rest_framework.pagination import PageNumberPagination

"""CRUD Nivel"""    
class NivelDetail(APIView):
    
    def get_object(self, pk):
        try:
            return Membresia_Nivel.objects.get(pk=pk)
        except Membresia_Nivel.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Nivel = self.get_object(pk)
        if Nivel is None:
            return Response({"error":"Nivel no encontrado"},status=status.HTTP_404_BAD_REQUEST)
        serializer = NivelSerializer(Nivel)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Nivel = self.get_object(pk)
        if Nivel in None:
            return Response({"error":"Nivel no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = NivelSerializer(Nivel,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Nivel = self.get_object(pk)
        if Nivel is None:
            return Response({"error":"Nivel no encontrado"},status=status.HTTP_404_NOT_FOUND)
        Nivel.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class NivelList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        nivel = Membresia_Nivel.objects.all()
        paginator = PageNumberPagination()
        paginated_niveles = paginator.paginate_queryset(nivel, request, view=self)
        serializer = NivelSerializer(paginated_niveles,many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self,request):
        serializer = NivelSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Membresia"""    
class MembresiaDetail(APIView):
    def get_object(self, pk):
        try:
            return Membresia.objects.get(pk=pk)
        except Membresia.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Membresia = self.get_object(pk)
        if Membresia is None:
            return Response({"error":"Membresia no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = MembresiaSerializer(Membresia)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Membresia = self.get_object(pk)
        if Membresia in None:
            return Response({"error":"Membresia no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = MembresiaSerializer(Membresia,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Membresia = self.get_object(pk)
        if Membresia is None:
            return Response({"error":"Membresia no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Membresia.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class MembresiaList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        membresia = Membresia.objects.all()
        paginator = PageNumberPagination()
        paginated_niveles = paginator.paginate_queryset(membresia, request, view=self)
        serializer = MembresiaSerializer(paginated_niveles,many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self,request):
        serializer = MembresiaSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Cliente"""    
class ClienteDetail(APIView):
    def get_object(self, pk):
        try:
            return Cliente.objects.get(pk=pk)
        except Cliente.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Cliente = self.get_object(pk)
        if Cliente is None:
            return Response({"error":"Cliente no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = ClienteSerializer(Cliente)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Cliente = self.get_object(pk)
        if Cliente in None:
            return Response({"error":"Cliente no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = ClienteSerializer(Cliente,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Cliente = self.get_object(pk)
        if Cliente is None:
            return Response({"error":"Cliente no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Cliente.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class ClienteList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        cliente = Cliente.objects.all()
        paginator = PageNumberPagination()
        paginated_niveles = paginator.paginate_queryset(cliente, request, view=self)
        serializer = ClienteSerializer(paginated_niveles,many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self,request):
        serializer = ClienteSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    
"""CRUD Periodo"""    
class PeriodoDetail(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get_object(self, pk):
        try:
            return Periodo.objects.get(pk=pk)
        except Periodo.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Periodo = self.get_object(pk)
        if Periodo is None:
            return Response({"error":"Periodo no encontrado"},status=status.HTTP_404_BAD_REQUEST)
        serializer = PeriodoSerializer(Periodo)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Periodo = self.get_object(pk)
        if Periodo in None:
            return Response({"error":"Periodo no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = PeriodoSerializer(Periodo,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Periodo = self.get_object(pk)
        if Periodo is None:
            return Response({"error":"Periodo no encontrado"},status=status.HTTP_404_NOT_FOUND)
        Periodo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class PeriodoList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        periodo = Periodo.objects.all()
        paginator = PageNumberPagination()
        paginated_niveles = paginator.paginate_queryset(periodo, request, view=self)
        serializer = PeriodoSerializer(paginated_niveles,many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self,request):
        serializer = PeriodoSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Compra"""    
class CompraDetail(APIView):
    def get_object(self, pk):
        try:
            return Compra.objects.get(pk=pk)
        except Compra.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Compra = self.get_object(pk)
        if Compra is None:
            return Response({"error":"Compra no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = CompraSerializer(Compra)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Compra = self.get_object(pk)
        if Compra in None:
            return Response({"error":"Compra no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = CompraSerializer(Compra,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Compra = self.get_object(pk)
        if Compra is None:
            return Response({"error":"Compra no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Compra.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class CompraList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        compra = Compra.objects.all()
        paginator = PageNumberPagination()
        paginated_niveles = paginator.paginate_queryset(compra, request, view=self)
        serializer = CompraSerializer(paginated_niveles,many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self,request):
        serializer = CompraSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)

"""CRUD Detalle"""    
class DetalleDetail(APIView):
    def get_object(self, pk):
        try:
            return Detalle_compra.objects.get(pk=pk)
        except Detalle_compra.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Detalle = self.get_object(pk)
        if Detalle is None:
            return Response({"error":"Detalle no encontrado"},status=status.HTTP_404_BAD_REQUEST)
        serializer = DetalleSerializer(Tienda)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Detalle = self.get_object(pk)
        if Detalle in None:
            return Response({"error":"Detalle no encontro"},status=status.HTTP_404_NOT_FOUND)
        serializer = DetalleSerializer(Tienda,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Detalle = self.get_object(pk)
        if Detalle is None:
            return Response({"error":"Detalle no encontrado"},status=status.HTTP_404_NOT_FOUND)
        Detalle.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class DetalleList(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        detalle = detalle.objects.all()
        paginator = PageNumberPagination()
        paginated_niveles = paginator.paginate_queryset(detalle, request, view=self)
        serializer = DetalleSerializer(paginated_niveles,many=True)
        return paginator.get_paginated_response(serializer.data)
    
    def post(self,request):
        serializer = DetalleSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)    

"""CRUD TIENDA"""    
class TiendaDetail(APIView):
    def get_object(self, pk):
        try:
            return Tienda.objects.get(pk=pk)
        except Tienda.DoesNotExist:
            return None
        
    def get(self,request,pk):
        Tienda = self.get_object(pk)
        if Tienda is None:
            return Response({"error":"tienda no encontrada"},status=status.HTTP_404_BAD_REQUEST)
        serializer = TiendaSerializer(Tienda)
        return Response(serializer.data)
    
    def put(self,request,pk):
        Tienda = self.get_object(pk)
        if Tienda in None:
            return Response({"error":"tienda no encontra"},status=status.HTTP_404_NOT_FOUND)
        serializer = TiendaSerializer(Tienda,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def detele(self,request,pk):
        Tienda = self.get_object(pk)
        if Tienda is None:
            return Response({"error":"tienda no encontrada"},status=status.HTTP_404_NOT_FOUND)
        Tienda.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
       
class TiendaList(APIView):
    def get(self,request):
        tiendas = Tienda.objects.all()
        serializer = TiendaSerializer(tiendas,many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer = TiendaSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)
    
"""CRUD MARCA"""
class MarcaDetail(APIView):
    """Obtener marca especifica"""
    def get_object(self, pk):
        try:
            return Marca.objects.get(pk=pk)
        except Marca.DoesNotExist:
            return None
    
    """Solicitud Get especifica"""
    def get(self,request,pk):
        Marca = self.get_object(pk)
        if Marca is None:
            return Response({"error":"Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        serializer = MarcaSerializer(Marca)
        return Response(serializer.data)
    
    """Solicitud Put"""
    def put(self,request,pk):
        Marca = self.gel_object(pk)
        if Marca is None:
            return Response({"error":"Producto no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = MarcaSerializer(Marca, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    """Solicitud delete"""
    def delete(self, request, pk):
        Marca = self.get_object(pk)
        if Marca is None:
            return Response(
                {"Error":"Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
            )
        Marca.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class Marcalist(APIView):
    """Listar todos las marcars"""
    def get(self,request):
        marcas = Marca.objects.all()
        serializer = MarcaSerializer(marcas, many=True)
        return Response(serializer.data) 
    
    """Crear un nuevo producto"""
    def post(self,request):
        serializer = MarcaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST0)
    
"""CRUD TIPO"""
class TipoDetail(APIView):
    """Obtener Tipo especifica"""
    def get_object(self, pk):
        try:
            return Tipo_producto.objects.get(pk=pk)
        except Tipo_producto.DoesNotExist:
            return None
    
    """Solicitud Get especifica"""
    def get(self,request,pk):
        Tipo = self.get_object(pk)
        if Tipo is None:
            return Response({"error":"Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        serializer = TipoSerializer(Tipo)
        return Response(serializer.data)
    
    """Solicitud Put"""
    def put(self,request,pk):
        Tipo = self.gel_object(pk)
        if Tipo is None:
            return Response({"error":"Producto no encontrado"},status=status.HTTP_404_NOT_FOUND)
        serializer = TipoSerializer(Marca, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    """Solicitud delete"""
    def delete(self, request, pk):
        Tipo = self.get_object(pk)
        if Tipo is None:
            return Response(
                {"Error":"Producto no encontrado"}, status=status.HTTP_404_NOT_FOUND
            )
        Tipo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class Tipolist(APIView):
    """Listar todos las marcars"""
    def get(self,request):
        Tipo = Tipo_producto.objects.all()
        serializer = TipoSerializer(Tipo, many=True)
        return Response(serializer.data) 
    
    """Crear un nuevo producto"""
    def post(self,request):
        serializer = TipoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST0)
