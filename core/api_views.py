from rest_framework import viewsets
from core.models import ParqueaderoPrivado, Profile
from core.api_serializers import ParqueaderoPrivadoSerializer, ProfileSerializer

class ParqueaderoPrivadoViewSet(viewsets.ModelViewSet):
    queryset = ParqueaderoPrivado.objects.all()
    serializer_class = ParqueaderoPrivadoSerializer

class ProfileViewSet(viewsets.ModelViewSet):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
