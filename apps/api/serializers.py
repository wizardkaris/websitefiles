from rest_framework import serializers
from django.contrib.auth import authenticate

from accounts.models import User
from blog.models import Category as BlogCategory
from blog.models import Post, Tag as BlogTag
from bookings.models import Booking
from portfolio.models import Project
from services.models import Service
from store.models import Product

from requests.models import ServiceRequest




class BlogCategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = BlogCategory
        fields = ["id", "name", "slug"]


class BlogTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogTag
        fields = ["id", "name", "slug"]


class PostSerializer(serializers.ModelSerializer):
    category = BlogCategorySerializer(read_only=True)
    tags = BlogTagSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "slug",
            "excerpt",
            "body",
            "status",
            "seo_title",
            "seo_description",
            "featured_image",
            "category",
            "tags",
            "created_at",
            "updated_at",
        ]


class ProjectSerializer(serializers.ModelSerializer):
    category = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            "id",
            "title",
            "slug",
            "category",
            "description",
            "technologies",
            "github_url",
            "live_url",
            "screenshot",
            "is_featured",
            "created_at",
        ]

    def get_category(self, obj):
        if not obj.category:
            return None
        return {"id": obj.category.id, "name": obj.category.name, "slug": obj.category.slug}


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "price",
            "image",
            "booking_enabled",
        ]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "price",
            "stock",
            "image",
            "is_active",
        ]


# Authentication Serializers
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'avatar', 'phone_number']
        read_only_fields = ['id']


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    password2 = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'first_name', 'last_name']

    def validate(self, data):
        if data['password'] != data.pop('password2'):
            raise serializers.ValidationError({'password': "Passwords don't match."})
        return data

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError('Invalid credentials')
        data['user'] = user
        return data


class BookingSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.get_full_name', read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id',
            'customer',
            'customer_name',
            'service_name',
            'scheduled_for',
            'device_details',
            'issue_description',
            'attachment',
            'status',
            'created_at',
        ]
        read_only_fields = ['customer', 'created_at', 'id']


class ServiceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequest
        fields = [
            'id',
            'service',
            'customer_name',
            'customer_email',
            'device_details',
            'issue_description',
            'attachment',
            'status',
            'created_at',
        ]
        read_only_fields = ['id', 'status', 'created_at']

