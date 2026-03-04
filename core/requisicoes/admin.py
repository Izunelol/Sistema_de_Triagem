from django.contrib import admin
from .models import Requisicao

@admin.register(Requisicao)
class RequisicaoAdmin(admin.ModelAdmin):
    list_display = ('id_externo', 'solicitante', 'tipo_item', 'quantidade', 'divisao_responsavel', 'status', 'criacao', 'atualizacao')
    list_filter = ('tipo_item', 'divisao_responsavel', 'status')
    search_fields = ('id_externo', 'solicitante', 'descricao')