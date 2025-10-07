from rest_framework import routers
from core.api_views import ParqueaderoPrivadoViewSet, ProfileViewSet

router = routers.DefaultRouter()
router.register(r'parqueaderos', ParqueaderoPrivadoViewSet)
router.register(r'perfiles', ProfileViewSet)

urlpatterns = router.urls
