from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token


User = get_user_model()


class RegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        created_user = User.objects.create_user(
            username=request.data.get('username'),
            password=request.data.get('password'),
            email=request.data.get('email'),
            type=request.data.get('type')
            )

        token, created = Token.objects.get_or_create(user=created_user)
        data = {
            'token': token.key,
            'username': created_user.username,
            'email': created_user.email,
            'user_id': created_user.id
        }

        return Response(data, status=status.HTTP_201_CREATED)