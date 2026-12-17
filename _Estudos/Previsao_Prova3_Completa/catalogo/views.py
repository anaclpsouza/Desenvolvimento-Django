from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import Categoria, Oficina


def principal(request):
    contexto = {
        'oficinas': Oficina.objects.select_related('categoria').filter(publicada=True)[:3],
        'total_oficinas': Oficina.objects.count(),
        'total_categorias': Categoria.objects.count(),
    }
    return render(request, 'catalogo/principal.html', contexto)


@login_required
@permission_required('catalogo.view_categoria', raise_exception=True)
def lista_categorias(request):
    categorias = Categoria.objects.all()
    return render(request, 'catalogo/lista_categorias.html', {'categorias': categorias})


@login_required
@permission_required('catalogo.view_oficina', raise_exception=True)
def lista_oficinas(request):
    oficinas = Oficina.objects.select_related('categoria').all()
    categorias = Categoria.objects.filter(ativa=True)
    return render(request, 'catalogo/lista_oficinas.html', {
        'oficinas': oficinas,
        'categorias': categorias,
    })


@login_required
@permission_required('catalogo.view_oficina', raise_exception=True)
def lista_oficinas_filtro(request):
    categoria_id = request.GET.get('categoria', '')
    publicada = request.GET.get('publicada', '')

    oficinas = Oficina.objects.select_related('categoria').all()
    if categoria_id:
        oficinas = oficinas.filter(categoria_id=categoria_id)
    if publicada == 'sim':
        oficinas = oficinas.filter(publicada=True)
    elif publicada == 'nao':
        oficinas = oficinas.filter(publicada=False)

    categorias = Categoria.objects.filter(ativa=True)
    return render(request, 'catalogo/lista_oficinas.html', {
        'oficinas': oficinas,
        'categorias': categorias,
        'categoria_selecionada': categoria_id,
        'publicada_selecionada': publicada,
    })


@login_required
@permission_required('catalogo.view_oficina', raise_exception=True)
def lista_oficinas_pesquisa(request):
    termo = request.GET.get('termo', '').strip()
    oficinas = Oficina.objects.select_related('categoria').filter(titulo__icontains=termo)
    categorias = Categoria.objects.filter(ativa=True)
    return render(request, 'catalogo/lista_oficinas.html', {
        'oficinas': oficinas,
        'categorias': categorias,
        'termo': termo,
    })


@login_required
@permission_required('catalogo.view_oficina', raise_exception=True)
def consulta_oficina(request, id_oficina):
    oficina = get_object_or_404(Oficina.objects.select_related('categoria'), id=id_oficina)
    instrutores = oficina.instrutor_set.all()
    return render(request, 'catalogo/consulta_oficina.html', {
        'oficina': oficina,
        'instrutores': instrutores,
    })


@login_required
@permission_required('catalogo.add_oficina', raise_exception=True)
def oficina_cria(request):
    if request.method == 'POST':
        Oficina.objects.create(
            titulo=request.POST.get('titulo'),
            descricao=request.POST.get('descricao') or None,
            categoria_id=request.POST.get('categoria'),
            data_inicio=request.POST.get('data_inicio'),
            data_fim=request.POST.get('data_fim') or None,
            local=request.POST.get('local') or None,
            limite_vagas=int(request.POST.get('limite_vagas')),
            publicada=request.POST.get('publicada') == 'on',
        )
        return redirect('catalogo:oficinas')

    categorias = Categoria.objects.filter(ativa=True)
    return render(request, 'catalogo/cria_oficina.html', {'categorias': categorias})


@login_required
@permission_required('catalogo.add_categoria', raise_exception=True)
def categoria_cria(request):
    if request.method == 'POST':
        Categoria.objects.create(
            nome=request.POST.get('nome'),
            descricao=request.POST.get('descricao') or None,
            ativa=request.POST.get('ativa') == 'on',
        )
        return redirect('catalogo:categorias')

    return render(request, 'catalogo/cria_categoria.html')
