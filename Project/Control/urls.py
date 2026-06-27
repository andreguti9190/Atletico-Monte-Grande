from django.urls import path
from .views import *

urlpatterns = [
    path('',Control,name='control'),
    path('user/', ListarUsuarios, name='listar_usuarios'),
    path('user/create/', CrearUsuario, name='crear_usuario'),
    path('user/edit/<int:id>/', EditarUsuario, name='editar_usuario'),
    path('user/delete/<int:id>/', EliminarUsuario, name='eliminar_usuario'),
    path('canchas/', ListarCanchas, name='listar_canchas'),
    path('canchas/create/', CrearCanchas, name='crear_cancha'),
    path('canchas/edit/<int:id>/', EditarCanchas, name='editar_cancha'),
    path('canchas/delete/<int:id>/', EliminarCancha, name='eliminar_cancha'),
]
