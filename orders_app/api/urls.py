from django.urls import path

from .views import BusinessUserOrdersView

urlpatterns = [
    path('order-count/<int:business_user_id>/', BusinessUserOrdersView.as_view(), name='order-count-business'),
]
