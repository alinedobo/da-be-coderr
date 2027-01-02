from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from ..models import Order
from .serializers import OrdersSerializer, OrderCreateSerializer, OrderPatchSerializer
from .permissions import IsCustomerUser, IsBusinessUser, IsOrderOwner
from rest_framework import generics
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from django.db.models import Q



User = get_user_model()


class BusinessUserOrdersInProgressView(APIView):

    def get(self, request, business_user_id):
        get_object_or_404(User, id=business_user_id, type='business')
        order_in_progress = Order.objects.filter(business_user_id=business_user_id, status='in_progress').count()
        return Response({'order_count': order_in_progress}, status=status.HTTP_200_OK)


class BusinessUserOrdersCompletedView(APIView):

    def get(self, request, business_user_id):
        get_object_or_404(User, id=business_user_id, type='business')
        orders_completed = Order.objects.filter(business_user_id=business_user_id, status='completed').count()
        return Response({'completed_order_count': orders_completed}, status=status.HTTP_200_OK)


class OrderListView(generics.ListCreateAPIView):
    serializer_class = OrdersSerializer
    permission_classes = [IsAuthenticated, IsCustomerUser]

    def get_queryset(self):
        orders = Order.objects.filter(Q(customer_user=self.request.user.id) | Q(business_user=self.request.user.id))
        return orders

    def perform_create(self, serializer):
        serializer.save(customer_user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OrderCreateSerializer
        return OrdersSerializer


class OrderDetailView(generics.UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderPatchSerializer
    permission_classes = [IsAuthenticated, IsBusinessUser, IsOrderOwner]