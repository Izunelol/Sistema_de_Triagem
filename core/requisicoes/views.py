from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import AllowAny
from .models import Requisicao
from .serializers import RequisicaoCreateSerializer, RequisicaoListSerializer

# Create your views here.


class RequisicaoViewSet(ModelViewSet):
    queryset = Requisicao.objects.all()
    permission_classes = [AllowAny]

    def get_serializer_class(self):
        if self.action == 'create':
            return RequisicaoCreateSerializer
        return RequisicaoListSerializer
