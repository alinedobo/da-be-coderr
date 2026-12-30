from rest_framework import serializers
from ..models import Offer, OfferDetails
from django.contrib.auth import get_user_model


User = get_user_model()


class UserDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username'
        ]


class OfferDetailsLinkSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()

    class Meta:
        model = OfferDetails
        fields = [
            'id',
            'url'
        ]

    def get_url(self, obj):
        return self.context['request'].build_absolute_uri(f"/api/offerdetails/{obj.id}/")


class OffersListSerializer(serializers.ModelSerializer):
    min_price = serializers.DecimalField(read_only=True, max_digits=10, decimal_places=2)
    min_delivery_time = serializers.IntegerField(read_only=True, min_value=0)
    user_details = UserDetailsSerializer(source='user', read_only=True)
    details = OfferDetailsLinkSerializer(many=True, read_only=True)

    class Meta:
        model = Offer
        fields = '__all__'


class IndividualOfferSerializer(OffersListSerializer):

    class Meta:
        model = Offer
        fields = [
            'id',
            'user',
            'title',
            'image',
            'description',
            'created_at',
            'updated_at',
            'details',
            'min_price',
            'min_delivery_time',
        ]



