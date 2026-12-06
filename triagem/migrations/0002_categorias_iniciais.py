
from django.db import migrations


def cadastrar_categorias(apps, schema_editor):
    Categoria = apps.get_model("triagem", "Categoria")

    categorias = [
        "Sintomas respiratórios",
        "Dor de cabeça e neurológicos",
        "Gastrointestinais",
        "Dores musculares/articulares",
        "Urinários",
        "Pele",
        "Febre/mal-estar",
        "Ouvido/nariz/garganta",
        "Oculares",
        "Outros",
    ]

    for nome in categorias:
        Categoria.objects.get_or_create(nome=nome)


class Migration(migrations.Migration):

    dependencies = [
        ("triagem", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(cadastrar_categorias),
    ]
