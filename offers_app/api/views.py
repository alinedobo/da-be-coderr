from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework import status
from rest_framework import generics
from ..models import Offer, OfferDetails
from .serializers import OffersListSerializer, IndividualOfferSerializer, OfferCreateSerializer, OfferDetailsSerializer
from .pagination import OffersPagination
from django.db.models import Min
from django_filters.rest_framework import DjangoFilterBackend
from .filters import OfferFilter
from rest_framework.filters import OrderingFilter, SearchFilter
from .permissions import IsBusinessUser, IsOfferCreator


class OffersListView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly, IsBusinessUser]
    queryset = Offer.objects.annotate(min_price=Min('details__price'), min_delivery_time=Min('details__delivery_time_in_days'))
    pagination_class = OffersPagination
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_class = OfferFilter
    ordering_fields = ['updated_at', 'min_price']
    search_fields = ['title', 'description']

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return OfferCreateSerializer
        return OffersListSerializer


class IndividualOfferView(generics.RetrieveDestroyAPIView):   #RetrieveUpdateDestroyAPIView
    permission_classes = [IsAuthenticated, IsOfferCreator]
    queryset = Offer.objects.annotate(min_price=Min('details__price'), min_delivery_time=Min('details__delivery_time_in_days'))
    serializer_class = IndividualOfferSerializer


class IndividualOfferDetailView(generics.RetrieveAPIView):
    queryset = OfferDetails.objects.all()
    serializer_class = OfferDetailsSerializer