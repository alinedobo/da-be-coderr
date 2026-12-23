
from rest_framework import serializers
from ..models import CustomUser
# from django.contrib.auth import get_user_model

# User = get_user_model()

class CustomUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repeated_password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'username',
            'password',
            'repeated_password',
            'email',
            'id',
            'type',
        ]
        extra_kwargs = {
            'email': {
                'required': True
            }
        }

    def validate(self, data):
        if data['password'] != data['repeated_password']:
            raise serializers.ValidationError(
                {"password": "Passwords do not match."}
                )
        return data


class UserProfileSerializer(serializers.ModelSerializer):
    user = serializers.IntegerField(source='id', read_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'user',
            'username',
            'first_name',
            'last_name',
            'file',
            'location',
            'tel',
            'description',
            'working_hours',
            'type',
            'email',
            'created_at'
        ]
        read_only_fields = ['username']


class BusinessProfileListSerializer(UserProfileSerializer):

    class Meta(UserProfileSerializer.Meta):
        fields = [
            'user',
            'username',
            'first_name',
            'last_name',
            'file',
            'location',
            'tel',
            'description',
            'working_hours',
            'type'
            ]

class CustomerProfileListSerializer(UserProfileSerializer):

    class Meta(UserProfileSerializer.Meta):
        fields = [
            'user',
            'username',
            'first_name',
            'last_name',
            'file',
            'uploaded_at',
            'type'
            ]