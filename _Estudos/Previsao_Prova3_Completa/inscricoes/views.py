from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from catalogo.models import Oficina
from pessoas.models import Participante
from .models import Inscricao


@login_required
@permission_required('inscricoes.add_inscricao', raise_exception=True)
def inscricao(request):
    if request.method == 'POST':
        Inscricao.objects.create(
            participante_id=request.POST.get('participante'),
            oficina_id=request.POST.get('oficina'),
            ativa=True,
        )
        return redirect('inscricoes:inscricao')

    inscricoes = Inscricao.objects.select_related('participante', 'oficina').all()
    participantes = Participante.objects.filter(ativo=True)
    oficinas = Oficina.objects.filter(publicada=True)
    return render(request, 'inscricoes/inscricao.html', {
        'inscricoes': inscricoes,
        'participantes': participantes,
        'oficinas': oficinas,
    })
