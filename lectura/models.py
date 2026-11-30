from django.db import models

from catalogo.models import Autor


class Libro(models.Model):
    class Estado(models.TextChoices):
        PENDIENTE = "pendiente", "Pendiente"
        LEYENDO = "leyendo", "Leyendo"
        LEIDO = "leido", "Leído"

    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Autor, on_delete=models.PROTECT, related_name="libros")
    isbn = models.CharField(max_length=13, blank=True)
    anio_publicacion = models.PositiveSmallIntegerField(null=True, blank=True)
    paginas = models.PositiveIntegerField(null=True, blank=True)
    estado = models.CharField(max_length=10, choices=Estado.choices, default=Estado.PENDIENTE)
    calificacion = models.PositiveSmallIntegerField(null=True, blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    version = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["-creado_en"]

    def __str__(self):
        return self.titulo