from django.db import models
from django.utils import timezone

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Zona(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    ubicacion = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.nombre


class Dispositivo(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="dispositivos")
    zona = models.ForeignKey(Zona, on_delete=models.PROTECT, related_name="dispositivos")
    consumo_limite_w = models.PositiveIntegerField(default=1000)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre


class Medicion(models.Model):
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE, related_name="mediciones")
    tomado_en = models.DateTimeField(default=timezone.now, db_index=True)
    consumo_w = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.dispositivo} @ {self.tomado_en:%Y-%m-%d %H:%M}"


class Alerta(models.Model):
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE, related_name="alertas")
    medicion = models.ForeignKey(Medicion, on_delete=models.SET_NULL, null=True, blank=True, related_name="alertas")
    mensaje = models.CharField(max_length=200)
    creada_en = models.DateTimeField(auto_now_add=True)
    atendida = models.BooleanField(default=False)

    def __str__(self):
        return f"Alerta {self.id} - {self.dispositivo}"
