from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from .serializers import CustomUserSerializer
from rest_framework import serializers


User = get_user_model()


class RegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = CustomUserSerializer(data=request.data)

        if serializer.is_valid():
            created_user = User.objects.create_user(
                username=serializer.validated_data.get('username'),
                password=serializer.validated_data.get('password'),
                email=serializer.validated_data.get('email'),
                type=serializer.validated_data.get('type')
                )

            token, created = Token.objects.get_or_create(user=created_user)
            data = {
                'token': token.key,
                'username': created_user.username,
                'email': created_user.email,
                'user_id': created_user.id
            }

            return Response(
                data,
                status=status.HTTP_201_CREATED
                )

        else:
            data = serializer.errors
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
                )