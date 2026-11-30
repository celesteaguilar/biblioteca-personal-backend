from rest_framework import viewsets

from .models import Libro
from .serializers import LibroSerializer


class LibroViewSet(viewsets.ModelViewSet):
    serializer_class = LibroSerializer

    def get_queryset(self):
        qs = Libro.objects.select_related("autor")
        estado = self.request.query_params.get("estado")
        autor = self.request.query_params.get("autor")
        if estado:
            qs = qs.filter(estado=estado)
        if autor:
            qs = qs.filter(autor_id=autor)
        return qs