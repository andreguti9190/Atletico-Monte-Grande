from django.shortcuts import render, redirect, get_object_or_404
from .models import Reserva, Cliente
from .forms import *

# Create your views here.
def Reserva_home(request):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    return render(request,'reserva/index.html')
def ListarReservas(request):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    data={}
    data['reservas']=Reserva.objects.all().order_by('-fecha')
    return render(request,'reserva/listarReservas.html',data)
def CrearReserva(request):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    data={}
    if request.method == 'POST':
        form=ReservaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_reservas')
        data['error'] = 'Error turno ya reservado'
    data['form']=ReservaForm()
    return render(request,'reserva/crearReserva.html',data)
def EditarReserva(request,id):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    data={}
    query = get_object_or_404(Reserva,Id=id)
    if request.method == 'POST':
        form=ReservaForm(data=request.POST,instance=query)
        if form.is_valid():
            form.save()
            return redirect('listar_reservas')
        data['error'] = 'Error turno ya reservado'
    data['form']=ReservaForm(instance=query)
    return render(request,'reserva/modificarReserva.html',data)
def EliminarReserva(request,id):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    reservaEliminar = get_object_or_404(Reserva, Id=id)
    data={}
    data['reserva']=reservaEliminar
    if request.method == "POST":
        reservaEliminar.delete()
        return redirect('listar_reservas')
    return render(request,'reserva/eliminarReserva.html',data)
def BuscarReserva(request):
    reservas = Reserva.objects.all()
    form = BuscarReservaForm(request.GET or None)
    if form.is_valid():
        filtros = {}
        for campo, valor in form.cleaned_data.items():
            if valor:
                filtros[campo] = valor
        reservas = reservas.filter(**filtros)
    return render(request, "reserva/buscarReserva.html", {
        "form": form,
        "reservas": reservas
    })
def ListarCliente(request):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    data={}
    data['clientes']=Cliente.objects.all()
    return render(request,'reserva/listarClientes.html',data)
def CrearCliente(request):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    data={}
    if request.method == 'POST':
        form=ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_clientes')
        data['error'] = 'Error con modificar los datos'
    data['form']=ClienteForm()
    return render(request,'reserva/crearCliente.html',data)
def EditarCliente(request,id):
    if(not request.session.get('usuarioRol')):
        return redirect('login')
    query = get_object_or_404(Cliente,Id=id)
    data={}
    if request.method == 'POST':
        form=ClienteForm(data=request.POST,instance=query)
        if form.is_valid():
            form.save()
            return redirect('listar_clientes')
        data['error'] = 'Error con modificar los datos'
    data['form']=ClienteForm(instance=query)
    return render(request,'reserva/modificarCliente.html',data)
def EliminarCliente(request,id):
    clienteEliminar = get_object_or_404(Cliente, Id=id)
    data={}
    data['cliente']=clienteEliminar
    if request.method == "POST":
        clienteEliminar.delete()
        return redirect('listar_clientes')
    return render(request,'reserva/eliminarCliente.html',data)