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
        read_only_fields = ['user']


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


class OfferDetailsSerializer(serializers.ModelSerializer):

    class Meta:
        model = OfferDetails
        fields = [
            'id',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type'
        ]


class OfferCreateSerializer(serializers.ModelSerializer):
    details = OfferDetailsSerializer(many=True)

    class Meta:
        model = Offer
        fields = [
            'id',
            'title',
            'image',
            'description',
            'details'
        ]

    def create(self, validated_data):
        details_data = validated_data.pop('details')
        new_offer = Offer.objects.create(**validated_data)
        for detail in details_data:
            OfferDetails.objects.create(offer=new_offer, **detail)
        return new_offer

    def validate_details(self, value):
        if len(value) != 3:
            raise serializers.ValidationError("An offer needs exactly 3 details: basic, standard, premium.")
        return value