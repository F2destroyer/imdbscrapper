from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FilmeViewSet

router = DefaultRouter()
router.register(r'filmes', FilmeViewSet, basename='filmes')

urlpatterns = [
    path('', include(router.urls)),
]
