from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = 'super_admin', 'Super Admin'
        TECHNICIAN = 'technician', 'Technician'
        CUSTOMER = 'customer', 'Customer'
        CONTENT_MANAGER = 'content_manager', 'Content Manager'

    role = models.CharField(max_length=30, choices=Role.choices, default=Role.CUSTOMER)
    phone_number = models.CharField(max_length=30, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
