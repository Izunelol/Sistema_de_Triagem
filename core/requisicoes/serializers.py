from rest_framework import serializers
from .models import Requisicao


class RequisicaoCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Requisicao
        fields = [
            'solicitante',
            'id_externo',
            'tipo_item',
            'descricao',
            'quantidade'
            ]


class RequisicaoListSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(
        source='get_status_display',
        read_only=True)

    class Meta:
        model = Requisicao
        fields = '__all__'
