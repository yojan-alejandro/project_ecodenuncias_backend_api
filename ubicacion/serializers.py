from rest_framework import serializers
from .models import Territorial, Municipio, Oficina, Dependencia

class TerritorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Territorial
        fields = '__all__'

class MunicipioSerializer(serializers.ModelSerializer):
    territorial_nombre = serializers.CharField(source='territorial.nombre_territorial', read_only=True)
    class Meta:
        model = Municipio
        fields = '__all__'

class OficinaSerializer(serializers.ModelSerializer):
    municipio_nombre = serializers.CharField(source='municipio.nombre_municipio', read_only=True)
    class Meta:
        model = Oficina
        fields = '__all__'

class DependenciaSerializer(serializers.ModelSerializer):
    oficina_nombre = serializers.CharField(source='oficina.nombre', read_only=True)
    class Meta:
        model = Dependencia
        fields = '__all__'