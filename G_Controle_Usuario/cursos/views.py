from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import Instrutor, PerfilInstrutor, Area


@login_required
def index(request):
    return render(request, 'cursos/index.html')


@login_required
@permission_required('cursos.add_instrutor', raise_exception=True)
def cria_instrutor(request):
    if request.method == 'POST':
        instrutor = Instrutor.objects.create(
            codigo=request.POST['codigo'],
            nome=request.POST['nome'],
            idade=request.POST['idade'],
            email=request.POST['email'],
            especialidade=request.POST['especialidade'],
            curriculo=request.POST.get('curriculo', '')
        )
        PerfilInstrutor.objects.create(
            instrutor=instrutor,
            biografia=request.POST['biografia'],
            linkedin=request.POST.get('linkedin', '')
        )
        return redirect('cursos:lista_instrutor')

    return render(request, 'cursos/cria_instrutor.html')


@login_required
@permission_required('cursos.view_instrutor', raise_exception=True)
def lista_instrutor(request):
    ordenacao = request.GET.get('ordenacao', '')
    if ordenacao != '':
        instrutores = Instrutor.objects.order_by(ordenacao)
    else:
        instrutores = Instrutor.objects.all()

    contexto = {'instrutores': instrutores}
    return render(request, 'cursos/lista_instrutor.html', contexto)


@login_required
@permission_required('cursos.view_instrutor', raise_exception=True)
def lista_instrutor_60(request):
    instrutores = Instrutor.objects.filter(idade__gte=60)
    contexto = {'instrutores': instrutores}
    return render(request, 'cursos/lista_instrutor_60.html', contexto)


@login_required
@permission_required('cursos.view_instrutor', raise_exception=True)
def consulta_instrutor(request, instrutor_id):
    instrutor = get_object_or_404(Instrutor, id=instrutor_id)
    perfil = get_object_or_404(PerfilInstrutor, instrutor=instrutor)

    contexto = {
        'instrutor': instrutor,
        'perfil': perfil
    }

    return render(request, 'cursos/consulta_instrutor.html', contexto)


@login_required
@permission_required('cursos.change_instrutor', raise_exception=True)
def atualiza_instrutor(request, instrutor_id):
    instrutor = get_object_or_404(Instrutor, id=instrutor_id)
    perfil = get_object_or_404(PerfilInstrutor, instrutor=instrutor)

    if request.method == 'POST':
        instrutor.nome = request.POST['nome']
        instrutor.idade = request.POST['idade']
        instrutor.email = request.POST['email']
        instrutor.especialidade = request.POST['especialidade']
        instrutor.curriculo = request.POST.get('curriculo', '')
        instrutor.ativo = request.POST.get('ativo', 'False') == 'True'
        instrutor.save()
        perfil.biografia = request.POST['biografia']
        perfil.linkedin = request.POST.get('linkedin', '')
        perfil.save()
        return redirect('cursos:lista_instrutor')

    contexto = {
        'instrutor': instrutor,
        'perfil': perfil
    }

    return render(request, 'cursos/atualiza_instrutor.html', contexto)


@login_required
@permission_required('cursos.delete_instrutor', raise_exception=True)
def exclui_instrutor(request, instrutor_id):
    instrutor = get_object_or_404(Instrutor, id=instrutor_id)
    perfil = get_object_or_404(PerfilInstrutor, instrutor=instrutor)

    perfil.delete()
    instrutor.delete()
    return redirect('cursos:lista_instrutor')


@login_required
@permission_required('cursos.add_area', raise_exception=True)
def cria_area(request):
    if request.method == 'POST':
        Area.objects.create(
            nome=request.POST['nome'],
            descricao=request.POST.get('descricao', ''),
            ativa=request.POST.get('ativa', 'False') == 'True'
        )
        return redirect('cursos:lista_area')
    return render(request, 'cursos/cria_area.html')


@login_required
@permission_required('cursos.view_area', raise_exception=True)
def lista_area(request):
    areas = Area.objects.all()
    contexto = {'areas': areas}
    return render(request, 'cursos/lista_area.html', contexto)


@login_required
@permission_required('cursos.view_area', raise_exception=True)
def consulta_area(request, area_id):
    area = get_object_or_404(Area, id=area_id)
    contexto = {'area': area}
    return render(request, 'cursos/consulta_area.html', contexto)


@login_required
@permission_required('cursos.delete_area', raise_exception=True)
def exclui_area(request, area_id):
    area = get_object_or_404(Area, id=area_id)
    area.delete()
    return redirect('cursos:lista_area')


@login_required
@permission_required('cursos.change_area', raise_exception=True)
def atualiza_area(request, area_id):
    area = get_object_or_404(Area, id=area_id)
    if request.method == 'POST':
        area.nome = request.POST['nome']
        area.descricao = request.POST.get('descricao', '')
        area.ativa = request.POST.get('ativa', 'False') == 'True'
        area.save()
        return redirect('cursos:lista_area')
    contexto = {'area': area}
    return render(request, 'cursos/atualiza_area.html', contexto)


@login_required
@permission_required('cursos.view_area', raise_exception=True)
def pesquisa_area(request):
    resultado = []
    termo = request.GET.get('nome', '')
    if termo:
        resultado = Area.objects.filter(nome__icontains=termo)
    contexto = {'resultado': resultado, 'termo': termo}
    return render(request, 'cursos/pesquisa_area.html', contexto)
