from django.db.models import ProtectedError
from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import Autor
from .serializers import AutorSerializer


class AutorViewSet(viewsets.ModelViewSet):
    # Sesion 13: CRUD completo (listar, crear, ver detalle, actualizar y eliminar).
    queryset = Autor.objects.all().order_by("id")
    serializer_class = AutorSerializer

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "No se puede eliminar un autor que tiene libros. Elimina o reasigna sus libros primero."},
                status=status.HTTP_409_CONFLICT,
            )