from django.urls import path

from .views import RegistrationView, CustomLoginView, UserProfileView, GetBusinessProfiles, GetCustomerProfiles


urlpatterns = [
    path('registration/', RegistrationView.as_view(), name='registration'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('profile/<int:pk>', UserProfileView.as_view(), name='profile-detail'),
    path('profiles/business/', GetBusinessProfiles.as_view(), name='business-profiles'),
    path('profiles/customer/', GetCustomerProfiles.as_view(), name='customer-profiles'),
]
