from django.shortcuts import render, get_object_or_404, redirect
from .models import Refeicao, Paciente


def listar_refeicoes(request):
    refeicoes_salvas = Refeicao.objects.all()

    contexto = {
        'minhas_refeicoes': refeicoes_salvas
    }

    return render(request, 'diario/lista.html', contexto)


def detalhe_refeicao(request, refeicao_id):
    refeicao = get_object_or_404(Refeicao, pk=refeicao_id)
    return render(request, 'diario/detalhe.html', {'refeicao': refeicao})


def adicionar_refeicao(request):
    pacientes = Paciente.objects.all()

    if request.method == 'POST':
        tipo = request.POST.get('tipo')
        observacao = request.POST.get('observacao')
        paciente_id = request.POST.get('paciente')

        paciente_selecionado = Paciente.objects.get(pk=paciente_id)

        Refeicao.objects.create(
            tipo=tipo,
            observacao=observacao,
            paciente=paciente_selecionado
        )
        return redirect('listar_refeicoes')

    return render(request, 'diario/form_refeicao.html', {'pacientes': pacientes})


def alterar_refeicao(request, refeicao_id):
    pacientes = Paciente.objects.all()
    refeicao = get_object_or_404(Refeicao, pk=refeicao_id)

    if request.method == 'POST':
        tipo = request.POST.get('tipo')
        observacao = request.POST.get('observacao')
        paciente_id = request.POST.get('paciente')

        paciente_selecionado = get_object_or_404(Paciente, pk=paciente_id)

        refeicao.tipo = tipo
        refeicao.observacao = observacao
        refeicao.paciente = paciente_selecionado

        refeicao.save()

        return redirect('listar_refeicoes')

    context = {
        'refeicao': refeicao,
        'pacientes': pacientes,
    }

    return render(request, 'diario/form_refeicao.html', context)


def excluir_refeicao(request, refeicao_id):
    refeicao = get_object_or_404(Refeicao, pk=refeicao_id)

    if request.method == 'POST':
        refeicao.delete()
        return redirect('listar_refeicoes')

    return render(request, 'diario/confirmar_exclusao.html', {'refeicao': refeicao})
