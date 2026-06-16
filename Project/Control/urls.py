from django.urls import path
from .views import *

urlpatterns = [
    path('',Control,name='control'),
    path('user/', ListarUsuarios, name='listar_usuarios'),
    path('user/create/', CrearUsuario, name='crear_usuario'),
    path('user/edit/<int:id>/', EditarUsuario, name='editar_usuario'),
]
