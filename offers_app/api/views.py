from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
from ..models import Offer
from .serializers import OffersListSerializer, IndividualOfferSerializer
from .pagination import OffersPagination
from django.db.models import Min
from django_filters.rest_framework import DjangoFilterBackend
from .filters import OfferFilter
from rest_framework.filters import OrderingFilter, SearchFilter


class OffersListView(generics.ListAPIView):
    permission_classes = [AllowAny]
    queryset = Offer.objects.annotate(min_price=Min('details__price'), min_delivery_time=Min('details__delivery_time_in_days'))
    pagination_class = OffersPagination
    serializer_class = OffersListSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_class = OfferFilter
    ordering_fields = ['updated_at', 'min_price']
    search_fields = ['title', 'description']


class IndividualOfferView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Offer.objects.annotate(min_price=Min('details__price'), min_delivery_time=Min('details__delivery_time_in_days'))
    serializer_class = IndividualOfferSerializer

