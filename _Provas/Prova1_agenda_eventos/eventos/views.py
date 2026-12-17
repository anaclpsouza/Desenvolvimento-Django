from pathlib import Path
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse, FileResponse

MATERIAIS_DIR = Path(__file__).resolve().parent / 'materiais'

dados_eventos = [
    {
        'id': 1,
        'titulo': 'EVENTO 1',
        'palestrante': 'Palestrante 1',
        'tipo': 'Palestra',
        'data': '13/10/2026',
        'vagas': 0,
        'valor_inscricao': 0.0,
        'descricao': 'Descrição evento 1',
        'material_pdf': '',
    },
    {
        'id': 2,
        'titulo': 'EVENTO 2',
        'palestrante': '',
        'tipo': 'Minicurso',
        'data': '13/10/2026',
        'vagas': 1,
        'valor_inscricao': 1000.0,
        'descricao': 'Descrição evento 2',
        'material_pdf': '',
    },
    {
        'id': 3,
        'titulo': 'EVENTO 3',
        'palestrante': 'Palestrante 3',
        'tipo': 'Palestra',
        'data': '15/10/2026',
        'vagas': 15,
        'valor_inscricao': 1010.0,
        'descricao': 'Descrição evento 3',
        'material_pdf': '',
    },
    {
        'id': 4,
        'titulo': 'EVENTO 4',
        'palestrante': 'Palestrante 4',
        'tipo': 'Workshop',
        'data': '20/10/2026',
        'vagas': 20,
        'valor_inscricao': 500.0,
        'descricao': 'Descrição evento 4',
        'material_pdf': 'material_evento_4.pdf',
    },
    {
        'id': 5,
        'titulo': 'EVENTO 5',
        'palestrante': 'Palestrante 5',
        'tipo': 'Minicurso',
        'data': '21/10/2026',
        'vagas': 1,
        'valor_inscricao': 50.0,
        'descricao': 'Descrição evento 5',
        'material_pdf': 'material_evento_5.pdf',
    },
]


def evento_por_id(id):
    for evento in dados_eventos:
        if evento['id'] == id:
            return evento
    return None


def lista(request):
    tipo = request.GET.get('tipo', '').strip()
    if tipo == '':
        eventos = dados_eventos
    else:
        eventos = [e for e in dados_eventos if e['tipo'].lower() == tipo.lower()]

    contexto = {
        'eventos': eventos,
        'tipo_selecionado': tipo,
    }
    return render(request, 'eventos/lista.html', contexto)


def detalhe(request, id):
    evento = evento_por_id(id)
    contexto = {
        'evento': evento,
    }
    return render(request, 'eventos/detalhe.html', contexto)


def detalhe_json(request, id):
    evento = evento_por_id(id)
    if evento is None:
        return JsonResponse({'erro': 'Evento não encontrado'}, status=404)
    return JsonResponse(evento)


def download(request, id):
    evento = evento_por_id(id)
    if evento and evento['material_pdf']:
        caminho = MATERIAIS_DIR / evento['material_pdf']
        if caminho.exists():
            return FileResponse(open(caminho, 'rb'), as_attachment=True, filename=evento['material_pdf'])
    return HttpResponse('Arquivo não encontrado.', status=404)
