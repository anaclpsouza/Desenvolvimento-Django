from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from catalogo.models import Oficina
from .models import Participante, PerfilParticipante, Instrutor


@login_required
@permission_required('pessoas.view_participante', raise_exception=True)
def pessoas(request):
    participantes = Participante.objects.all()
    instrutores = Instrutor.objects.prefetch_related('oficina').all()
    return render(request, 'pessoas/lista_pessoas.html', {
        'participantes': participantes,
        'instrutores': instrutores,
    })


@login_required
@permission_required('pessoas.add_participante', raise_exception=True)
def participante_cria(request):
    if request.method == 'POST':
        participante = Participante.objects.create(
            nome=request.POST.get('nome'),
            email=request.POST.get('email'),
            telefone=request.POST.get('telefone') or None,
            ativo=request.POST.get('ativo') == 'on',
        )
        data_nascimento = request.POST.get('data_nascimento')
        if data_nascimento:
            PerfilParticipante.objects.create(
                participante=participante,
                biografia=request.POST.get('biografia') or None,
                data_nascimento=data_nascimento,
            )
        return redirect('pessoas:pessoas')

    return render(request, 'pessoas/cria_participante.html')


@login_required
@permission_required('pessoas.add_instrutor', raise_exception=True)
def instrutor_cria(request):
    if request.method == 'POST':
        instrutor = Instrutor.objects.create(
            nome=request.POST.get('nome'),
            email=request.POST.get('email'),
            mini_biografia=request.POST.get('mini_biografia') or None,
            ativo=request.POST.get('ativo') == 'on',
        )
        oficinas_ids = request.POST.getlist('oficinas')
        if oficinas_ids:
            instrutor.oficina.set(oficinas_ids)
        return redirect('pessoas:pessoas')

    oficinas = Oficina.objects.all()
    return render(request, 'pessoas/cria_instrutor.html', {'oficinas': oficinas})
