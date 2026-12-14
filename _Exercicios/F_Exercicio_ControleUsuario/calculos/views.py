from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Operacao


@login_required
def index(request):
    return render(request, 'calculos/index.html')


@login_required
@permission_required('calculos.add_operacao', raise_exception=True)
def realizar_operacao(request):
    erro = None
    if request.method == 'POST':
        try:
            num1 = int(request.POST['num1'])
            num2 = int(request.POST['num2'])
        except (KeyError, ValueError):
            erro = 'Informe dois números inteiros válidos.'
        else:
            operacao = request.POST.get('operacao', '')
            if operacao == 'soma':
                res = float(num1 + num2)
            elif operacao == 'subtracao':
                res = float(num1 - num2)
            elif operacao == 'multiplicacao':
                res = float(num1 * num2)
            elif operacao == 'divisao':
                if num2 == 0:
                    erro = 'Não é possível realizar divisão por zero.'
                else:
                    res = num1 / num2
            else:
                erro = 'Operação inválida.'

            if erro is None:
                registro = Operacao.objects.create(
                    num1=num1,
                    num2=num2,
                    operacao=operacao,
                    resultado=res,
                    usuario=request.user,
                )
                return redirect('calculos:resultado', operacao_id=registro.id)

    return render(
        request,
        'calculos/operacao.html',
        {'operacoes': Operacao.OPERACAO_CHOICES, 'erro': erro},
    )


@login_required
@permission_required('calculos.add_operacao', raise_exception=True)
def resultado(request, operacao_id):
    registro = get_object_or_404(Operacao, id=operacao_id)
    return render(request, 'calculos/resultado.html', {'operacao': registro})


@login_required
@permission_required('calculos.view_operacao', raise_exception=True)
def lista_operacoes(request):
    operacoes = Operacao.objects.select_related('usuario').all()
    return render(request, 'calculos/lista_operacoes.html', {'operacoes': operacoes})


@login_required
@permission_required(['calculos.view_operacao', 'calculos.delete_operacao'], raise_exception=True)
def lista_exclusao(request):
    operacoes = Operacao.objects.select_related('usuario').all()
    return render(request, 'calculos/lista_exclusao.html', {'operacoes': operacoes})


@login_required
@permission_required(['calculos.view_operacao', 'calculos.delete_operacao'], raise_exception=True)
def excluir_operacao(request, operacao_id):
    registro = get_object_or_404(Operacao, id=operacao_id)
    if request.method == 'POST':
        registro.delete()
    return redirect('calculos:lista_exclusao')
