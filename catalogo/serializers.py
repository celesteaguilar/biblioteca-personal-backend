from rest_framework import serializers

from .models import Autor


class AutorSerializer(serializers.ModelSerializer):
    total_libros = serializers.IntegerField(source="libros.count", read_only=True)

    class Meta:
        model = Autor
        fields = ['id', 'nombre', 'pais', 'total_libros']
        read_only_fields = ['id']

    def validate_nombre(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("El nombre debe tener al menos 2 caracteres.")
        return value