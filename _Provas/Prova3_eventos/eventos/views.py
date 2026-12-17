from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Evento, Participante, Inscricao


def home(request):
    return render(request, 'eventos/home.html')

@login_required
@permission_required('eventos.view_evento', raise_exception=True)
def lista_eventos(request):
    eventos = Evento.objects.filter(inscricoes_abertas=True)
    return render(request, 'eventos/lista_eventos.html', {'eventos': eventos})

@login_required
@permission_required('eventos.add_inscricao', raise_exception=True)
def inscricao(request):
    if request.method == 'POST':
            evento = Evento.objects.get(id=request.POST['evento'])
            participante = Participante.objects.get(usuario_id=request.POST['participante'])

            Inscricao.objects.create(
                evento=evento,
                participante=participante,
                confirmada = False
            )
            
            return redirect('eventos:home')
    
    eventos = Evento.objects.filter(inscricoes_abertas=True)
    participantes = Participante.objects.all()
    return render(request, 'eventos/inscricao.html', {
            'eventos': eventos,
            'participantes': participantes,
    })
    
