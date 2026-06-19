from django.urls import include, path

from .routers import router
from .views import api_root

app_name = 'api'

urlpatterns = [
    path('', api_root, name='api-root'),
    path('', include(router.urls)),
]

