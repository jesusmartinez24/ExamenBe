from django.shortcuts import render, redirect
from .models import Auto
from .forms import AutoForm

def lista_autos(request):
    autos = Auto.objects.all()
    return render(request,'lista_autos.html',{'autos':autos})

def agregar_auto(request):
    form = AutoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/')
    return render(request,'agregar_auto.html',{'form':form})