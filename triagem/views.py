
from django.shortcuts import render, get_object_or_404
from django.db import transaction

from .models import Categoria, Pergunta, Triagem, Resposta


def tela_triagem(request):
    categorias = Categoria.objects.filter(ativa=True)

    categoria_selecionada = None
    perguntas = []
    erro = None
    triagem_registrada = False

    if request.method == "POST":
        categoria_id = request.POST.get("categoria")

        if categoria_id:
            categoria_selecionada = get_object_or_404(
                Categoria,
                id=categoria_id,
                ativa=True
            )

            perguntas = list(
                Pergunta.objects.filter(
                    categoria=categoria_selecionada
                ).order_by("ordem")
            )

            if "registrar" in request.POST:
                respostas = []

                for pergunta in perguntas:
                    valor = request.POST.get(
                        f"resposta_{pergunta.id}", ""
                    ).strip()

                    if not valor:
                        erro = "Responda a todas as perguntas."
                        break

                    if pergunta.tipo_resposta == "sim_nao":
                        if valor not in ["Sim", "Não"]:
                            erro = "Uma das respostas é inválida."
                            break

                    respostas.append((pergunta, valor))

                intensidade_raw = request.POST.get("intensidade", "").strip()
                duracao_raw = request.POST.get("duracao_dias", "").strip()
                relato_livre = request.POST.get("relato_livre", "").strip()

                intensidade = None
                duracao_dias = None

                if intensidade_raw:
                    try:
                        intensidade = int(intensidade_raw)
                        if intensidade < 0 or intensidade > 10:
                            erro = "A intensidade deve estar entre 0 e 10."
                    except ValueError:
                        erro = "Informe uma intensidade válida."

                if duracao_raw:
                    try:
                        duracao_dias = int(duracao_raw)
                        if duracao_dias < 0:
                            erro = "A duração não pode ser negativa."
                    except ValueError:
                        erro = "Informe uma duração válida."

                if len(relato_livre) > 500:
                    erro = "O relato deve ter no máximo 500 caracteres."

                if not perguntas:
                    erro = "Esta categoria não possui perguntas cadastradas."

                if not erro:
                    with transaction.atomic():
                        nova_triagem = Triagem.objects.create(
                            categoria=categoria_selecionada,
                            intensidade=intensidade,
                            duracao_dias=duracao_dias,
                            relato_livre=relato_livre,
                            status="Pre_triagem_registrada"
                        )

                        for pergunta, valor in respostas:
                            Resposta.objects.create(
                                triagem=nova_triagem,
                                pergunta=pergunta,
                                resposta=valor
                            )

                    triagem_registrada = True

    return render(
        request,
        "triagem/triagem.html",
        {
            "categorias": categorias,
            "categoria_selecionada": categoria_selecionada,
            "perguntas": perguntas,
            "erro": erro,
            "triagem_registrada": triagem_registrada,
        }
    )
