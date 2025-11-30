from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from services.views import ServiceViewSet
from chat.views import chat_api

router = routers.DefaultRouter()
router.register(r'services', ServiceViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/chat/', chat_api),
]
