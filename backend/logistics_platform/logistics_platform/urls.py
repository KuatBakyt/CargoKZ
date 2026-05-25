from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from loads.views import LoadViewSet
from trucks.views import TruckViewSet

router = DefaultRouter()
router.register(r'loads', LoadViewSet)
router.register(r'trucks', TruckViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
