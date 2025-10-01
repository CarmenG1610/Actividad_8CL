from django.contrib import admin
from .models import EstudiantePublicador, EstudianteAutoriza, Publicacion

admin.site.register(EstudiantePublicador)
admin.site.register(EstudianteAutoriza)
admin.site.register(Publicacion)
