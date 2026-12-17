from django.shortcuts import render

dados = [
    {
        'id': 1,
        'nome': 'ana',
        'email': 'ANA@GMAIL.COM',
        'curso': 'bsi',
        'periodo': 8,
    },
    {
        'id': 2,
        'nome': 'marcelo',
        'email': 'marcelo@gmail.com',
        'curso': 'bsi',
        'periodo': None,
    },
    {
        'id': 3,
        'nome': 'roger',
        'email': 'roger@gmail.com',
        'curso': 'bsi',
        'periodo': 1,
    },
]


def perfil(request, id):
    participante = None
    for item in dados:
        if item['id'] == id:
            participante = item
            break

    contexto = {
        'participante': participante,
    }
    return render(request, 'participantes/perfil.html', contexto)
