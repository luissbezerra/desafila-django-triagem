
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    descricao = models.TextField(blank=True)

    acao_imediata = models.CharField(
        max_length=100,
        default="Continuar_Questionario"
    )

    ordem_exibicao = models.PositiveIntegerField(default=0)

    ativa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["ordem_exibicao"]

    def __str__(self):
        return self.nome


class Pergunta(models.Model):

    TIPOS_RESPOSTA = [
        ("sim_nao", "Sim ou Não"),
        ("texto", "Texto"),
    ]

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name="perguntas"
    )

    texto = models.TextField()

    tipo_resposta = models.CharField(
        max_length=30,
        choices=TIPOS_RESPOSTA,
        default="sim_nao"
    )

    obrigatoria = models.BooleanField(default=True)

    ordem = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Pergunta"
        verbose_name_plural = "Perguntas"
        ordering = ["ordem"]

    def __str__(self):
        return self.texto


class Triagem(models.Model):

    STATUS_CHOICES = [
        (
            "Pre_triagem_registrada",
            "Pré-triagem registrada"
        ),
    ]

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="triagens",
        null=True,
        blank=True
    )

    intensidade = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10)
        ]
    )

    duracao_dias = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    relato_livre = models.TextField(blank=True)

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default="Pre_triagem_registrada"
    )

    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Triagem"
        verbose_name_plural = "Triagens"
        ordering = ["-criada_em"]

    def __str__(self):
        return f"Triagem {self.id}"


class Resposta(models.Model):

    triagem = models.ForeignKey(
        Triagem,
        on_delete=models.CASCADE,
        related_name="respostas"
    )

    pergunta = models.ForeignKey(
        Pergunta,
        on_delete=models.CASCADE,
        related_name="respostas"
    )

    resposta = models.TextField()

    class Meta:
        verbose_name = "Resposta"
        verbose_name_plural = "Respostas"
        constraints = [
            models.UniqueConstraint(
                fields=["triagem", "pergunta"],
                name="resposta_unica_por_pergunta"
            )
        ]

    def __str__(self):
        return f"Resposta da triagem {self.triagem_id}"
