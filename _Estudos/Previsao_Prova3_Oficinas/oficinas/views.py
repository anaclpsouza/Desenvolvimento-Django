from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Oficina, Inscricao, Participante


def home(request):
    return render(request, 'oficinas/home.html')


@login_required
@permission_required('oficinas.view_oficina', raise_exception=True)
def oficinas_disponiveis(request):
    oficinas = Oficina.objects.filter(disponivel=True)
    return render(request, 'oficinas/oficinas_disponiveis.html', {'oficinas': oficinas})


@login_required
@permission_required('oficinas.add_inscricao', raise_exception=True)
def registrar_inscricao(request):
    if request.method == 'POST':
        oficina = Oficina.objects.get(id=request.POST['oficina'])
        participante = Participante.objects.get(id=request.POST['participante'])

        Inscricao.objects.create(
            oficina=oficina,
            participante=participante,
        )

        oficina.disponivel = False
        oficina.save()

        return redirect('oficinas:home')

    oficinas = Oficina.objects.filter(disponivel=True)
    participantes = Participante.objects.all()
    return render(request, 'oficinas/inscricao.html', {
        'oficinas': oficinas,
        'participantes': participantes,
    })
