from django.urls import path

from .views import OffersListView, IndividualOfferView, IndividualOfferDetailView


urlpatterns = [
    path('offers/', OffersListView.as_view(), name='offers'),
    path('offers/<int:pk>/', IndividualOfferView.as_view(), name='offer-detail'),
    path('offerdetails/<int:pk>/', IndividualOfferDetailView.as_view(), name='offerdetails-detail'),
]
