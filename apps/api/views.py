"""API views and utilities."""

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse


@api_view(['GET'])
def api_root(request, format=None):
    """API root view with links to all endpoints."""
    return Response({
        'authentication': {
            'register': reverse('auth-register', request=request),
            'login': reverse('auth-login', request=request),
            'logout': reverse('auth-logout', request=request),
            'me': reverse('auth-me', request=request),
        },
        'content': {
            'posts': reverse('posts-list', request=request),
            'projects': reverse('projects-list', request=request),
            'services': reverse('services-list', request=request),
            'products': reverse('products-list', request=request),
        },
        'users': {
            'users': reverse('users-list', request=request),
        },
        'bookings': {
            'bookings': reverse('bookings-list', request=request),
            'my_bookings': reverse('bookings-my-bookings', request=request),
        },
    })

