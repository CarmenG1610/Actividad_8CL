from django import forms
from .models import EstudiantePublicador, EstudianteAutoriza, Publicacion, Comentario


class EstudiantePublicadorForm(forms.ModelForm):
    class Meta:
        model = EstudiantePublicador
        fields = ['nombre', 'apellido', 'correo', 'telefono', 'puesto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'puesto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Puesto'}),
        }


class EstudianteAutorizaForm(forms.ModelForm):
    class Meta:
        model = EstudianteAutoriza
        fields = ['nombre', 'apellido', 'correo', 'telefono', 'puesto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}),
            'correo': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Correo electrónico'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Teléfono'}),
            'puesto': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Puesto'}),
        }


class PublicacionForm(forms.ModelForm):
    class Meta:
        model = Publicacion
        fields = ['titulo', 'contenido', 'estudiante_publicador', 'estudiante_autoriza']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Contenido'}),
            'estudiante_publicador': forms.Select(attrs={'class': 'form-control'}),
            'estudiante_autoriza': forms.Select(attrs={'class': 'form-control'}),
        }


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['publicacion', 'estudiante', 'contenido']
        widgets = {
            'publicacion': forms.Select(attrs={'class': 'form-control'}),
            'estudiante': forms.Select(attrs={'class': 'form-control'}),
            'contenido': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Escribe tu comentario'}),
        }
