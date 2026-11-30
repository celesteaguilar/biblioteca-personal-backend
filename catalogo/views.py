from rest_framework import viewsets

from .models import Autor
from .serializers import AutorSerializer


class AutorViewSet(viewsets.ModelViewSet):
    # Sesion 13: CRUD completo (listar, crear, ver detalle, actualizar y eliminar).
    queryset = Autor.objects.all().order_by("id")
    serializer_class = AutorSerializer