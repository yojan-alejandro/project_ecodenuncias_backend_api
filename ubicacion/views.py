from rest_framework import generics
from .models import Territorial, Municipio, Oficina, Dependencia
from .serializers import TerritorialSerializer, MunicipioSerializer, OficinaSerializer, DependenciaSerializer

class TerritorialListCreateView(generics.ListCreateAPIView):
    queryset = Territorial.objects.all()
    serializer_class = TerritorialSerializer

class TerritorialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Territorial.objects.all()
    serializer_class = TerritorialSerializer

class MunicipioListCreateView(generics.ListCreateAPIView):
    queryset = Municipio.objects.all()
    serializer_class = MunicipioSerializer

class MunicipioDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Municipio.objects.all()
    serializer_class = MunicipioSerializer

class OficinaListCreateView(generics.ListCreateAPIView):
    queryset = Oficina.objects.all()
    serializer_class = OficinaSerializer

class OficinaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Oficina.objects.all()
    serializer_class = OficinaSerializer

class DependenciaListCreateView(generics.ListCreateAPIView):
    queryset = Dependencia.objects.all()
    serializer_class = DependenciaSerializer

class DependenciaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Dependencia.objects.all()
    serializer_class = DependenciaSerializer