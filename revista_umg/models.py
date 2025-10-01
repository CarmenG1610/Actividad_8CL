from django.db import models

class EstudiantePublicador(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    puesto = models.CharField(max_length=100, null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Estudiante publicador"
        verbose_name_plural = "Estudiantes publicadores"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class EstudianteAutoriza(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150, unique=True, null=True, blank=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    puesto = models.CharField(max_length=100, null=True, blank=True)
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Estudiante autoriza"
        verbose_name_plural = "Estudiantes autorizan"

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Publicacion(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    estudiante_publicador = models.ForeignKey(
        EstudiantePublicador,
        on_delete=models.CASCADE,
        related_name="publicaciones"
    )
    estudiante_autoriza = models.ForeignKey(
        EstudianteAutoriza,
        on_delete=models.CASCADE,
        related_name="autorizaciones"
    )
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Publicación"
        verbose_name_plural = "Publicaciones"

    def __str__(self):
        return f"{self.titulo} ({self.fecha_creacion})"


class Comentario(models.Model):
    publicacion = models.ForeignKey(
        Publicacion,
        on_delete=models.CASCADE,
        related_name='comentarios'
    )
    estudiante = models.ForeignKey(
        EstudiantePublicador,  # solo publicadores pueden comentar
        on_delete=models.CASCADE
    )
    contenido = models.TextField()
    fecha_creacion = models.DateField(auto_now_add=True)

    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"

    def __str__(self):
        return f"Comentario de {self.estudiante} en {self.publicacion}"
