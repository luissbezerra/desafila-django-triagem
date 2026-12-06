
from django.db import migrations


def cadastrar_dados(apps, schema_editor):
    Categoria = apps.get_model("triagem", "Categoria")
    Pergunta = apps.get_model("triagem", "Pergunta")

    nomes_categorias = [
        "Sintomas respiratórios",
        "Dor de cabeça e sintomas neurológicos",
        "Sintomas gastrointestinais",
        "Dores musculares e articulares",
        "Sintomas urinários",
        "Problemas de pele",
        "Febre e mal-estar geral",
        "Sintomas de ouvido, nariz e garganta",
        "Sintomas oculares",
        "Outros sintomas",
    ]

    categorias = list(Categoria.objects.order_by("id"))

    if len(categorias) != 10:
        raise RuntimeError(
            "Era esperado encontrar exatamente 10 categorias."
        )

    for ordem, categoria in enumerate(categorias, start=1):
        categoria.nome = nomes_categorias[ordem - 1]
        categoria.acao_imediata = "Continuar_Questionario"
        categoria.ordem_exibicao = ordem
        categoria.ativa = True
        categoria.save()

    perguntas_por_categoria = [
        [
            ("Você está com tosse?", "sim_nao"),
            ("Você está sentindo falta de ar?", "sim_nao"),
            ("Você está apresentando febre?", "sim_nao"),
            ("Há quantos dias os sintomas começaram?", "texto"),
        ],
        [
            ("Você está sentindo dor de cabeça?", "sim_nao"),
            ("A dor começou de forma súbita e muito intensa?", "sim_nao"),
            ("Você está sentindo fraqueza ou dormência em alguma parte do corpo?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está sentindo dor abdominal?", "sim_nao"),
            ("Você está apresentando náuseas ou vômitos?", "sim_nao"),
            ("Você está com diarreia?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está sentindo dores musculares?", "sim_nao"),
            ("Você está sentindo dores nas articulações?", "sim_nao"),
            ("Você apresenta inchaço ou dificuldade para movimentar alguma articulação?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está sentindo dor ou ardência ao urinar?", "sim_nao"),
            ("Você está urinando com mais frequência que o habitual?", "sim_nao"),
            ("Você percebeu sangue na urina?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está apresentando coceira na pele?", "sim_nao"),
            ("Você percebeu manchas ou vermelhidão na pele?", "sim_nao"),
            ("Você está apresentando feridas, bolhas ou inchaço na pele?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está apresentando febre?", "sim_nao"),
            ("Você está sentindo cansaço ou fraqueza fora do habitual?", "sim_nao"),
            ("Você está apresentando calafrios ou suor excessivo?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está sentindo dor de ouvido ou dor de garganta?", "sim_nao"),
            ("Você está apresentando congestão nasal ou coriza?", "sim_nao"),
            ("Você está com dificuldade para engolir?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está sentindo dor ou desconforto nos olhos?", "sim_nao"),
            ("Você está apresentando vermelhidão ou secreção nos olhos?", "sim_nao"),
            ("Você percebeu alguma alteração ou perda de visão?", "sim_nao"),
            ("Há quanto tempo esses sintomas começaram?", "texto"),
        ],
        [
            ("Você está apresentando febre ou mal-estar?", "sim_nao"),
            ("Os sintomas estão dificultando suas atividades diárias?", "sim_nao"),
            ("Descreva os sintomas que você está sentindo e há quanto tempo começaram.", "texto"),
        ],
    ]

    for categoria, perguntas in zip(categorias, perguntas_por_categoria):
        for ordem, (texto, tipo) in enumerate(perguntas, start=1):
            Pergunta.objects.get_or_create(
                categoria=categoria,
                ordem=ordem,
                defaults={
                    "texto": texto,
                    "tipo_resposta": tipo,
                    "obrigatoria": True,
                },
            )


def reverter_dados(apps, schema_editor):
    Categoria = apps.get_model("triagem", "Categoria")
    Pergunta = apps.get_model("triagem", "Pergunta")

    Pergunta.objects.all().delete()

    nomes = [
        "Sintomas respiratórios",
        "Dor de cabeça e sintomas neurológicos",
        "Sintomas gastrointestinais",
        "Dores musculares e articulares",
        "Sintomas urinários",
        "Problemas de pele",
        "Febre e mal-estar geral",
        "Sintomas de ouvido, nariz e garganta",
        "Sintomas oculares",
        "Outros sintomas",
    ]

    Categoria.objects.filter(nome__in=nomes).update(
        ordem_exibicao=0
    )


class Migration(migrations.Migration):

    dependencies = [
        ("triagem", "0003_alter_categoria_options_alter_pergunta_options_and_more"),
    ]

    operations = [
        migrations.RunPython(cadastrar_dados, reverter_dados),
    ]
