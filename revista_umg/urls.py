from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.inicio, name='inicio'),
    path('estudiantes/', views.estudiantes, name='estudiantes'),
    path('publicaciones/', views.publicaciones, name='publicaciones'),
    path('contacto/', views.contacto, name='contacto'),


    path('estudiantes_publicador/nuevo/', views.nuevo_publicador, name='nuevo_publicador'),
    path('estudiantes_autoriza/nuevo/', views.nuevo_autoriza, name='nuevo_autoriza'),
    path('publicaciones/nuevo/', views.nueva_publicacion, name='nueva_publicacion'),
    path('comentarios/nuevo/', views.nuevo_comentario, name='nuevo_comentario'),

    path('publicaciones/<int:id>/editar/', views.editar_publicacion, name='editar_publicacion'),
    path('publicaciones/<int:id>/', views.detalle_publicacion, name='detalle_publicacion'),

 
path('estudiantes_publicador/<int:id>/', views.detalle_publicador, name='detalle_publicador'),
path('estudiantes_publicador/<int:id>/editar/', views.editar_publicador, name='editar_publicador'),

path('estudiantes_autoriza/<int:id>/', views.detalle_autoriza, name='detalle_autoriza'),
path('estudiantes_autoriza/<int:id>/editar/', views.editar_autoriza, name='editar_autoriza'),
]
