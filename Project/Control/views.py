from django.shortcuts import render, redirect, get_object_or_404
from Api.models import Usuario
from .models import Cancha
from Api.forms import UsuarioForm
from .forms import CanchaForm
from django.core.mail import send_mail
import secrets
import threading

def enviar_mail_async(subject, message, from_email, recipient_list):
    send_mail(subject, message, from_email, recipient_list, fail_silently=False)

def send_email_thread(subject, message, from_email, recipient_list):
    thread = threading.Thread(
        target=enviar_mail_async,
        args=(subject, message, from_email, recipient_list)
    )
    thread.start()

# Create your views here.
def Control(request):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    return render(request,'control/index.html')
def ListarUsuarios(request):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    data={}
    data['usuarios']=Usuario.objects.all()
    return render(request,'control/listarUsuarios.html',data)
def CrearUsuario(request):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    data={}
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            user =form.save(commit=False)
            clave = secrets.token_urlsafe(8)
            user.Clave = clave
            user.save()
            send_email_thread(
                subject=f"""Usuario creado para el empleado {user.Nombre}""",
                message=f"""Su cuenta fue creada correctamente \nSu email: {user.Email} \nSu Contraseña: {user.Clave}""",
                from_email=None,  
                recipient_list=[user.Email],
                 fail_silently=False,
            )
            return redirect('listar_usuarios')
        data['error'] = 'Error con el ingreso de los datos'
    data['form']= UsuarioForm()
    return render(request,'control/crearUsuario.html',data)
def EditarUsuario(request,id):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    data={}
    query = get_object_or_404(Usuario,Id=id)
    data['form']= UsuarioForm(instance=query)
    if request.method == 'POST':
        form = UsuarioForm(data=request.POST,instance=query)
        if form.is_valid():
            user =form.save(commit=False)
            clave = secrets.token_urlsafe(8)
            user.Clave = clave
            user.save()
            if user.Activo:
                send_email_thread(
                    subject=f"""Usuario modificado para el empleado {user.Nombre}""",
                    message=f"""Su cuenta fue modificada correctamente \nSu email: {user.Email} \nSu Contraseña: {user.Clave}""",
                    from_email=None,  
                    recipient_list=[user.Email],
                    fail_silently=False,
                )
            return redirect('listar_usuarios')
        data['error'] = 'Error con modificar los datos'
    return render(request,'control/modificarUsuario.html',data)
def EliminarUsuario(request,id):
    usuarioEliminar = get_object_or_404(Usuario,Id=id)
    data = {}
    data['usuario']=usuarioEliminar
    if request.method == "POST":
        usuarioEliminar.delete()
        return redirect('listar_usuarios')
    return render(request,'control/eliminarUsuario.html',data)
def ListarCanchas(request):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    data={}
    data['canchas']=Cancha.objects.all()
    return render(request,'control/listarCanchas.html',data)
def CrearCanchas(request):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    data={}
    if request.method == 'POST':
        form = CanchaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('listar_canchas')
        data['error'] = 'Error con el ingreso de los datos'
    data['form']= CanchaForm()
    return render(request,'control/crearCanchas.html',data)
def EditarCanchas(request,id):
    if(request.session.get('usuarioRol') != 'admin'):
        return redirect('login')
    data={}
    query = get_object_or_404(Cancha,Id=id)
    data['form']= CanchaForm(instance=query)
    if request.method == 'POST':
        form = CanchaForm(request.POST, request.FILES, instance=query)
        if form.is_valid():
            form.save()
            return redirect('listar_canchas')
        data['error'] = 'Error con modificar los datos'
    return render(request,'control/modificarCanchas.html',data)
def EliminarCancha(request,id):
    canchaEliminar = get_object_or_404(Cancha,Id=id)
    data = {}
    data['cancha']=canchaEliminar
    if request.method == "POST":
        canchaEliminar.delete()
        return redirect('listar_canchas')
    return render(request,'control/eliminarCancha.html',data)