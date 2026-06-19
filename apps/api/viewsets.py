from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token

from accounts.models import User
from blog.models import Post
from bookings.models import Booking
from portfolio.models import Project
from services.models import Service
from store.models import Product

from .serializers import (
    UserSerializer,
    UserRegisterSerializer,
    LoginSerializer,
    PostSerializer,
    ProjectSerializer,
    ServiceSerializer,
    ProductSerializer,
    BookingSerializer,
    ServiceRequestSerializer,
)



from requests.models import ServiceRequest


class ServiceRequestViewSet(viewsets.ModelViewSet):
    """API endpoint for service requests."""


    serializer_class = ServiceRequestSerializer
    permission_classes = [IsAuthenticated]
    queryset = ServiceRequest.objects.all()

    def get_queryset(self):
        if self.request.user.is_staff:
            return ServiceRequest.objects.all()
        return ServiceRequest.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)






class PublishedPostsViewSet(viewsets.ReadOnlyModelViewSet):
    """Public endpoint for published blog posts."""

    serializer_class = PostSerializer
    permission_classes = [AllowAny]
    queryset = Post.objects.all()
    search_fields = ['title', 'body', 'category__name', 'tags__name']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']
    filterset_fields = ['category', 'status']

    def get_queryset(self):
        return Post.objects.published().select_related("category").prefetch_related("tags")


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [AllowAny]
    queryset = Project.objects.all()
    search_fields = ['title', 'description', 'technologies', 'category__name']
    ordering_fields = ['created_at', 'title', 'is_featured']
    ordering = ['-created_at']
    filterset_fields = ['category', 'is_featured']


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ServiceSerializer
    permission_classes = [AllowAny]
    queryset = Service.objects.all()
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price']
    ordering = ['name']
    filterset_fields = ['booking_enabled']


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [AllowAny]
    queryset = Product.objects.filter(is_active=True)
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'price', 'stock']
    ordering = ['name']
    filterset_fields = ['is_active']


class BookingViewSet(viewsets.ModelViewSet):
    """API endpoint for service bookings."""
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    queryset = Booking.objects.all()
    filterset_fields = ['status', 'service_name']
    ordering_fields = ['created_at', 'scheduled_for']
    ordering = ['-created_at']

    def get_queryset(self):
        """Users only see their own bookings unless they're staff."""
        if self.request.user.is_staff:
            return Booking.objects.all()
        return Booking.objects.filter(customer=self.request.user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_bookings(self, request):
        """Get current user's bookings."""
        bookings = Booking.objects.filter(customer=request.user).order_by('-created_at')
        serializer = self.get_serializer(bookings, many=True)
        return Response(serializer.data)


class AuthViewSet(viewsets.ViewSet):
    """Authentication endpoints."""
    permission_classes = [AllowAny]

    @action(detail=False, methods=['post'])
    def register(self, request):
        """Register a new user."""
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'user': UserSerializer(user).data,
                'token': token.key,
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def login(self, request):
        """Login user and return token."""
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'user': UserSerializer(user).data,
                'token': token.key,
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        """Logout user by deleting their token."""
        request.user.auth_token.delete()
        return Response({'detail': 'Successfully logged out.'})

    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def me(self, request):
        """Get current user info."""
        serializer = UserSerializer(request.user)
        return Response(serializer.data)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    """Public user profiles."""
    queryset = User.objects.filter(is_staff=False)
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    search_fields = ['username', 'first_name', 'last_name']
    ordering = ['username']
