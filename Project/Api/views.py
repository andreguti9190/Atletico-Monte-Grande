from django.shortcuts import render, redirect
from .forms import *

# Create your views here.
def Home(request):
    return render(request,'api/index.html')
def About(request):
    return render(request,'api/about.html')
def Contact(request):
    return render(request,'api/contact.html')
def Login(request):
    data={}
    if request.method == 'POST':
        form =UsuarioLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['Email']
            clave = form.cleaned_data['Clave']
            usuario = Usuario.objects.filter(
            Email=email,
            Clave=clave
        ).first()
        if usuario:
            if usuario.Activo:
                request.session['usuarioId'] = usuario.Id
                request.session['usuarioNombre'] = usuario.Nombre
                request.session['usuarioRol'] = usuario.RolUsuario.Nombre
                return redirect('home')
            else:
                data['error']='Usuario inactivo'
        else:
            data['error']='Usuario o contraseña es incorrecto'
    data['form']=UsuarioLoginForm()
    return render(request,'api/login.html',data)

def Logout(request):
    request.session.flush()
    return redirect('login')