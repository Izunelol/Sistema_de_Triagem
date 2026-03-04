from django.db import models

# Create your models here.


class Base(models.Model):

    criacao = models.DateTimeField(auto_now_add=True)
    atualizacao = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Requisicao(Base):

    TIPO_CONSUMO = 'consumo'
    TIPO_PERMANENTE = 'permanente'

    TIPO_ITEM_CHOICES = [
        (TIPO_CONSUMO, 'Consumo'),
        (TIPO_PERMANENTE, 'Permanente'),
    ]

    DIVISAO_ALMOXARIFADO = 'Almoxarifado'
    DIVISAO_PATRIMONIO = 'Patrimonio'

    DIVISAO_RESPONSAVEL_CHOICES = [
        (DIVISAO_ALMOXARIFADO, 'Almoxarifado'),
        (DIVISAO_PATRIMONIO, 'Patrimônio'),
    ]

    class StatusChoices(models.TextChoices):
        EM_TRIAGEM = 'ET', 'Em Triagem'
        DEMANDA_REPRIMIDA = 'DR', 'Demanda Reprimida'
        SEPARACAO_FISICA = 'SF', 'Separação Física'
        ENVIADO = 'EV', 'Enviado'
        ENTREGUE = 'EN', 'Entregue'

    solicitante = models.CharField(
        max_length=255,
        blank=False,
        null=False
        )
    id_externo = models.CharField(
        max_length=255,
        unique=True,
        blank=False,
        null=False
        )
    tipo_item = models.CharField(
        max_length=20,
        choices=TIPO_ITEM_CHOICES,
        blank=False,
        null=False
        )
    descricao = models.TextField(
        blank=True,
        null=True
        )
    quantidade = models.PositiveIntegerField(
        blank=False,
        null=False
        )
    divisao_responsavel = models.CharField(
        max_length=255,
        choices=DIVISAO_RESPONSAVEL_CHOICES,
        blank=True,
        null=True
        )
    status = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        choices=StatusChoices.choices,
        default=StatusChoices.EM_TRIAGEM
        )

    def alocar_divisao_responsavel(self):
        if self.tipo_item == self.TIPO_CONSUMO:  # 'consumo'
            self.divisao_responsavel = self.DIVISAO_ALMOXARIFADO
        elif self.tipo_item == self.TIPO_PERMANENTE:  # 'permanente'
            self.divisao_responsavel = self.DIVISAO_PATRIMONIO
        else:
            self.divisao_responsavel = None

    def save(self, *args, **kwargs):
        self.alocar_divisao_responsavel()
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Requisição'
        verbose_name_plural = 'Requisições'
        ordering = ['-criacao']
