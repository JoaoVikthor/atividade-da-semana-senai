# main/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required  # IMPORTAÇÃO OBRIGATÓRIA PARA PROTEGER AS ROTAS
from django.contrib import messages
from .models import Servidor
from .forms import ServidorModelForm
from django.contrib.auth.forms import UserCreationForm #importacao do formulario de 

@login_required  # BLOQUEIA VISITANTES ANÔNIMOS NESTA VIEW
def painel_principal(request):
    equipamentos = Servidor.objects.all()
    contexto = {
        'lista_servidores': equipamentos,
        'departamento': 'NOC Central'
    }
    return render(request, 'main/painel.html', contexto)

@login_required  # BLOQUEIA VISITANTES ANÔNIMOS NESTA VIEW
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

@login_required  # BLOQUEIA VISITANTES ANÔNIMOS NESTA VIEW
def editar_servidor(request, pk):
    servidor_objeto = get_object_or_404(Servidor, pk=pk) 
    #Se o operador confirmou clicando no botao de exclusao (POST)
    if request.method == 'POST':
        form = ServidorModelForm(request.POST, instance=servidor_objeto)
        if form.is_valid():
            form.save()
            messages.info(request, f"O servidor '{servidor_objeto.nome}' foi atualizado com sucesso!")
            return redirect('painel_home')
    else:
        form = ServidorModelForm(instance=servidor_objeto)
    return render(request, 'main/editar.html', {'form': form, 'servidor': servidor_objeto}) 

def registrar_operador(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            novo_usuario = form.save()  # Salva o novo usuário com a senha criptografada de forma segura
            messages.success(request, f"A conta técnica do operador '{novo_usuario.username}' foi criada! Faça login.")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'main/registro.html', {'form': form}) 

# main/views.py (Adicione esta nova view ao final do arquivo)
@login_required  # BLOQUEIA VISITANTES ANÔNIMOS NESTA VIEW
def excluir_servidor(request, pk):
    servidor_objeto = get_object_or_404(Servidor, pk=pk)

    # Se o operador confirmou clicando no botão de exclusão (POST)
    if request.method == 'POST':
        nome_temporario = servidor_objeto.nome
        servidor_objeto.delete()  # Remove permanentemente o registro da tabela do banco de dados SQLite
        messages.error(request, f"O servidor '{nome_temporario}' foi excluído e removido do NOC.")
        return redirect('painel_home')

    # Se for apenas uma solicitação de leitura (GET), exibe a página de confirmação
    return render(request, 'main/confirmar_exclusao.html', {'servidor': servidor_objeto})