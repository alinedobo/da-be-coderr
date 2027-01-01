from django.urls import path

from .views import BusinessUserOrdersInProgressView, BusinessUserOrdersCompletedView, OrderListView

urlpatterns = [
    path('order-count/<int:business_user_id>/', BusinessUserOrdersInProgressView.as_view(), name='order-count-business'),
    path('completed-order-count/<int:business_user_id>/', BusinessUserOrdersCompletedView.as_view(), name='completed-order-count'),
    path('orders/', OrderListView.as_view(), name='orders'),
]
