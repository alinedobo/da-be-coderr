from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    TYPE_CHOICES = [
        ('business', 'Business'),
        ('customer', 'Customer')
    ]
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    location = models.CharField(max_length=50, default="")
    description = models.TextField(default="")
    tel = models.TextField(max_length=15, default="")
    working_hours = models.TextField(default="")
