from django.shortcuts import render, redirect, get_object_or_404
from .models import Publicacion, EstudianteAutoriza, EstudiantePublicador, Comentario
from .forms import EstudiantePublicadorForm, EstudianteAutorizaForm, PublicacionForm, ComentarioForm



# PÁGINAS PRINCIPALES

def inicio(request):
    return render(request, 'revista_umg/home.html')

def estudiantes(request):
    estudiantes_autoriza = EstudianteAutoriza.objects.all()
    estudiantes_publicador = EstudiantePublicador.objects.all()
    return render(request, 'revista_umg/estudiantes.html', {
        'estudiantes_autoriza': estudiantes_autoriza,
        'estudiantes_publicador': estudiantes_publicador,
    })

def publicaciones(request):
    publicaciones = Publicacion.objects.all()
    return render(request, 'revista_umg/lista_publicaciones.html', {
        'publicaciones': publicaciones
    })

def contacto(request):
    return render(request, 'revista_umg/contacto.html')



# VISTAS DE FORMULARIOS 


# Nuevo Estudiante Publicador
def nuevo_publicador(request):
    if request.method == 'POST':
        form = EstudiantePublicadorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('estudiantes')
    else:
        form = EstudiantePublicadorForm()
    return render(request, 'revista_umg/nuevo_publicador.html', {'form': form})

# Nuevo Estudiante Autoriza
def nuevo_autoriza(request):
    if request.method == 'POST':
        form = EstudianteAutorizaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('estudiantes')
    else:
        form = EstudianteAutorizaForm()
    return render(request, 'revista_umg/nuevo_autoriza.html', {'form': form})

# Nueva Publicación
def nueva_publicacion(request):
    if request.method == 'POST':
        form = PublicacionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('publicaciones')
    else:
        form = PublicacionForm()
    return render(request, 'revista_umg/nueva_publicacion.html', {'form': form})

# Nuevo Comentario
def nuevo_comentario(request):
    if request.method == 'POST':
        form = ComentarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('publicaciones')
    else:
        form = ComentarioForm()
    return render(request, 'revista_umg/nuevo_comentario.html', {'form': form})


# --------------------
# DETALLE Y EDITAR PUBLICACIÓN
# --------------------

def detalle_publicacion(request, id):
    publicacion = get_object_or_404(Publicacion, id=id)
    return render(request, 'revista_umg/detalle_publicacion.html', {
        'publicacion': publicacion
    })

def editar_publicacion(request, id):
    publicacion = get_object_or_404(Publicacion, id=id)
    if request.method == 'POST':
        form = PublicacionForm(request.POST, instance=publicacion)
        if form.is_valid():
            form.save()
            return redirect('publicaciones')
    else:
        form = PublicacionForm(instance=publicacion)
    return render(request, 'revista_umg/nueva_publicacion.html', {
        'form': form
    })



# DETALLE Y EDITAR ESTUDIANTE PUBLICADOR

def detalle_publicador(request, id):
    estudiante = get_object_or_404(EstudiantePublicador, id=id)
    return render(request, 'revista_umg/detalle_publicador.html', {
        'estudiante': estudiante
    })

def editar_publicador(request, id):
    estudiante = get_object_or_404(EstudiantePublicador, id=id)
    if request.method == 'POST':
        form = EstudiantePublicadorForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('estudiantes')
    else:
        form = EstudiantePublicadorForm(instance=estudiante)
    return render(request, 'revista_umg/nuevo_publicador.html', {'form': form})



# DETALLE Y EDITAR ESTUDIANTE AUTORIZA


def detalle_autoriza(request, id):
    estudiante = get_object_or_404(EstudianteAutoriza, id=id)
    return render(request, 'revista_umg/detalle_autoriza.html', {'estudiante': estudiante})

def editar_autoriza(request, id):
    estudiante = get_object_or_404(EstudianteAutoriza, id=id)
    if request.method == 'POST':
        form = EstudianteAutorizaForm(request.POST, instance=estudiante)
        if form.is_valid():
            form.save()
            return redirect('estudiantes')
    else:
        form = EstudianteAutorizaForm(instance=estudiante)
    return render(request, 'revista_umg/nuevo_autoriza.html', {'form': form})
