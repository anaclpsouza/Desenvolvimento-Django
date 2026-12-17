from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Livro, Emprestimo, Leitor


def home(request):
    return render(request, 'biblioteca/home.html')


@login_required
@permission_required('biblioteca.view_livro', raise_exception=True)
def livros_disponiveis(request):
    livros = Livro.objects.filter(disponivel=True)
    return render(request, 'biblioteca/livros_disponiveis.html', {'livros': livros})


@login_required
@permission_required('biblioteca.add_emprestimo', raise_exception=True)
def registrar_emprestimo(request):
    if request.method == 'POST':
        livro = Livro.objects.get(id=request.POST['livro'])
        leitor = Leitor.objects.get(id=request.POST['leitor'])

        Emprestimo.objects.create(
            livro=livro,
            leitor=leitor
        )

        livro.disponivel = False
        livro.save()

        return redirect('biblioteca:home')

    livros = Livro.objects.filter(disponivel=True)
    leitores = Leitor.objects.all()
    return render(request, 'biblioteca/emprestimo.html', {'livros': livros, 'leitores': leitores})