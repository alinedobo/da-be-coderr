from django.urls import path

from .views import BusinessUserOrdersInProgressView, BusinessUserOrdersCompletedView, OrderListView, OrderDetailView

urlpatterns = [
    path('order-count/<int:business_user_id>/', BusinessUserOrdersInProgressView.as_view(), name='order-count-business'),
    path('completed-order-count/<int:business_user_id>/', BusinessUserOrdersCompletedView.as_view(), name='completed-order-count'),
    path('orders/', OrderListView.as_view(), name='orders'),
    path('orders/<int:pk>', OrderDetailView.as_view(), name='order-detail'),
]
