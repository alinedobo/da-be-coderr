from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    TYPE_CHOICES = [
        ('business', 'Business'),
        ('customer', 'Customer')
    ]
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    location = models.CharField(max_length=50, default="", blank="")
    description = models.TextField(default="", blank=True)
    tel = models.TextField(max_length=15, default="", blank=True)
    working_hours = models.TextField(default="", blank=True)
    file = models.ImageField(upload_to='photos/', height_field=None, width_field=None, max_length=None, null=True)
    created_at = models.DateTimeField(blank=False, auto_now_add=True)
    uploaded_at = models.DateTimeField(null=True, blank=True)
