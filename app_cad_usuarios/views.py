from django.shortcuts import render
from .models import Usuario

# Create your views here.
def home(request):
    return render(request, 'usuarios/home.html')

#request é um parametro imbutido no django que permite acessar os dados que estão dentro da página

def usuarios(request):
    #salvar os dados da tela no banco de dados
    novo_usuario = Usuario()
    novo_usuario.nome = request.POST.get('nome')
    novo_usuario.idade = request.POST.get('idade')
    novo_usuario.save()

    #exibis todos os usuarios já cadastrado em uma nova página
    usuarios = { #dicionário
        'usuarios': Usuario.objects.all()
    }
    
    #retornar os dados para a página de listagem de usuários
    return render(request, 'usuarios/usuarios.html', usuarios)