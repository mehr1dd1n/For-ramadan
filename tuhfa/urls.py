from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'viloyatlar', views.RegionViewSet, basename='region')
router.register(r'shaharlar', views.CityViewSet, basename='city')
router.register(r'vaqtlar', views.RamadanTimeViewSet, basename='ramadantime')

urlpatterns = [
    path('', include(router.urls)),
]