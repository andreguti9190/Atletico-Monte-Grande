from django.shortcuts import render, redirect, get_object_or_404
from Api.models import Usuario
from Api.forms import UsuarioForm

# Create your views here.
def Control(request):
    return render(request,'control/index.html')
def ListarUsuarios(request):
    data={}
    data['usuarios']=Usuario.objects.all()
    return render(request,'control/listarUsuarios.html',data)
def CrearUsuario(request):
    data={}
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_usuarios')
        data['error'] = 'Error con el ingreso de los datos'
    data['form']= UsuarioForm()
    return render(request,'control/crearUsuario.html',data)
def EditarUsuario(request,id):
    data={}
    query = get_object_or_404(Usuario,Id=id)
    data['form']= UsuarioForm(instance=query)
    if request.method == 'POST':
        form = UsuarioForm(data=request.POST,instance=query)
        if form.is_valid():
            form.save()
            return redirect('listar_usuarios')
        data['error'] = 'Error con modificar los datos'
    return render(request,'control/modificarUsuario.html',data)
