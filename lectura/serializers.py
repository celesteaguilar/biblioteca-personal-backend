from datetime import date

from rest_framework import serializers

from .models import Libro


class LibroSerializer(serializers.ModelSerializer):
    autor_nombre = serializers.CharField(source="autor.nombre", read_only=True)

    class Meta:
        model = Libro
        fields = [
            "id", "titulo", "autor", "autor_nombre", "isbn", "anio_publicacion",
            "paginas", "estado", "calificacion", "creado_en", "version",
        ]
        read_only_fields = ["id", "creado_en", "version"]

    def validate_titulo(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("El título no puede estar vacío.")
        return value

    def validate_isbn(self, value):
        if value and (not value.isdigit() or len(value) not in (10, 13)):
            raise serializers.ValidationError("El ISBN debe tener 10 o 13 dígitos numéricos.")
        return value

    def validate_anio_publicacion(self, value):
        if value is not None and not (1000 <= value <= date.today().year):
            raise serializers.ValidationError("Año de publicación inválido.")
        return value

    def validate_calificacion(self, value):
        if value is not None and not (1 <= value <= 5):
            raise serializers.ValidationError("La calificación debe estar entre 1 y 5.")
        return value

    def validate(self, data):
        estado = data.get("estado", getattr(self.instance, "estado", None))
        calificacion = data.get("calificacion", getattr(self.instance, "calificacion", None))
        if calificacion is not None and estado != Libro.Estado.LEIDO:
            raise serializers.ValidationError(
                {"calificacion": "Solo se puede calificar un libro con estado 'leido'."}
            )
        return data