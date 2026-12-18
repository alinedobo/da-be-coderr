from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    TYPE_CHOICES = [
        ('business', 'Business'),
        ('customer', 'Customer')
    ]
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)