from django.urls import path

from .views import ServiceRequestSuccessView, ServiceRequestView

app_name = 'requests'

urlpatterns = [
    path('service-request/', ServiceRequestView.as_view(), name='service_request'),
    path('service-request/success/', ServiceRequestSuccessView.as_view(), name='service_request_success'),
]

