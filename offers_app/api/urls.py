from django.urls import path

from .views import OffersListView, IndividualOfferView


urlpatterns = [
    path('offers/', OffersListView.as_view(), name='offers'),
    path('offers/<int:pk>/', IndividualOfferView.as_view(), name='offer-detail'),
]
