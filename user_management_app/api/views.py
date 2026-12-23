from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import get_user_model
from rest_framework.authtoken.models import Token
from .serializers import CustomUserSerializer, UserProfileSerializer, BusinessProfileListSerializer, CustomerProfileListSerializer
from rest_framework import serializers
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework import generics
from .permissions import IsProfileUser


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


class CustomLoginView(ObtainAuthToken):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = self.serializer_class(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, created = Token.objects.get_or_create(user=user)
            data = {
                'token': token.key,
                'username': user.username,
                'email': user.email,
                'user_id': user.id
            }
            return Response(data, status=status.HTTP_200_OK)

        else:
            data = serializer.errors
            return Response(data, status=status.HTTP_400_BAD_REQUEST)


class UserProfileView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsProfileUser, IsAuthenticated]


class GetBusinessProfiles(generics.ListAPIView):
    queryset = User.objects.filter(type='business')
    serializer_class = BusinessProfileListSerializer


class GetCustomerProfiles(generics.ListAPIView):
    queryset = User.objects.filter(type='customer')
    serializer_class = CustomerProfileListSerializer