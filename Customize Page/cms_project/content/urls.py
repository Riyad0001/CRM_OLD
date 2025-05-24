from rest_framework.routers import DefaultRouter
from .views import PageContentViewSet

router = DefaultRouter()
router.register(r'content', PageContentViewSet)

urlpatterns = router.urls
