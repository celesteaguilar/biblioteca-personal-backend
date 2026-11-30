from django.db import transaction
from rest_framework import viewsets
from rest_framework.exceptions import APIException, ValidationError

from .models import Libro
from .serializers import LibroSerializer


class ConflictoDeVersion(APIException):
    status_code = 409
    default_detail = "Otra persona modificó este libro mientras lo editabas. Recarga e intenta de nuevo."
    default_code = "conflicto_version"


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

    def perform_update(self, serializer):
        # Transacción atómica: el bloqueo de fila y la comparación de versión
        # ocurren juntos, así dos ediciones simultáneas no se pisan.
        with transaction.atomic():
            actual = Libro.objects.select_for_update().get(pk=serializer.instance.pk)
            version_cliente = self.request.data.get("version")
            if version_cliente is not None:
                try:
                    version_cliente = int(version_cliente)
                except (TypeError, ValueError):
                    raise ValidationError({"version": "La versión debe ser un número."})
                if version_cliente != actual.version:
                    raise ConflictoDeVersion()
            serializer.save(version=actual.version + 1)