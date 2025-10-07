from rest_framework import serializers
from core.models import ParqueaderoPrivado, Profile

class ParqueaderoPrivadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParqueaderoPrivado
        fields = '__all__'

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
