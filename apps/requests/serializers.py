from rest_framework import serializers

from .models import ServiceRequest


class ServiceRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequest
        fields = [
            "id",
            "service",
            "customer_name",
            "customer_email",
            "device_details",
            "issue_description",
            "attachment",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "status", "created_at"]

