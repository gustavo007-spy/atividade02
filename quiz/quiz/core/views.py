from django.shortcuts import render

# Create your views here.

def inicial(request):
    return render(request, 'index.html')

def correcao(request):
    nome = request.POST['nome']
    resultado1 = ''
    resultado2 = ''
    resultado3 = ''

    resposta1 = request.POST['resposta1']
    resposta2 = request.POST['resposta2']
    resposta3 = request.POST['resposta3']

    if resposta1 == 'CMN':
        resultado1 = "ACERTOU"
    else:
        resultado1 = "ERROU"

    if resposta2 == 'M1':
        resultado2 = "ACERTOU"
    else:
        resultado2 = "ERROU"

    if resposta3 == '03':
        resultado3 = "ACERTOU"
    else:
        resultado3 = "ERROU"

    context = {
        'nome': nome,
        'resultado1': resultado1,
        'resultado2': resultado2,
        'resultado3': resultado3
    }
    return render(request, 'correcao.html', context)