from rest_framework.routers import DefaultRouter

from .viewsets import (
    AuthViewSet,
    BookingViewSet,
    ProductViewSet,
    PublishedPostsViewSet,
    ProjectViewSet,
    ServiceRequestViewSet,
    ServiceViewSet,
    UserViewSet,
)



router = DefaultRouter()

# Authentication endpoints
router.register(r"auth", AuthViewSet, basename="auth")
router.register(r"users", UserViewSet, basename="users")

# Public content endpoints
router.register(r"posts", PublishedPostsViewSet, basename="posts")
router.register(r"projects", ProjectViewSet, basename="projects")
router.register(r"services", ServiceViewSet, basename="services")
router.register(r"products", ProductViewSet, basename="products")

# Authenticated endpoints
router.register(r"bookings", BookingViewSet, basename="bookings")
router.register(r"service-requests", ServiceRequestViewSet, basename="service-requests")


