from rest_framework.routers import DefaultRouter
from .views import RequisicaoViewSet

router = DefaultRouter()
router.register(r'requisicoes', RequisicaoViewSet, basename='requisicao')

urlpatterns = router.urls
