# main/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages  # IMPORTAÇÃO OBRIGATÓRIA PARA OS ALERTAS
from .models import Servidor
from .forms import ServidorModelForm

def painel_principal(request):
    equipamentos = Servidor.objects.all()
    contexto = {
        'lista_servidores': equipamentos,
        'departamento': 'NOC Central'
    }
    return render(request, 'main/painel.html', contexto)

def cadastrar_servidor(request):
    if request.method == 'POST':
        form = ServidorModelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Novo servidor de rede cadastrado com sucesso! ✔️")
            return redirect('painel_home')
    else:
        form = ServidorModelForm()
    return render(request, 'main/cadastro.html', {'form': form})

def editar_servidor(request, pk):
    servidor_objeto = get_object_or_404(Servidor, pk=pk)
    if request.method == 'POST':
        form = ServidorModelForm(request.POST, instance=servidor_objeto)
        if form.is_valid():
            form.save()
            messages.info(request, f"O servidor '{servidor_objeto.hostname}' foi atualizado com sucesso!")
            return redirect('painel_home')
    else:
        form = ServidorModelForm(instance=servidor_objeto)
    return render(request, 'main/editar.html', {'form': form, 'servidor': servidor_objeto})