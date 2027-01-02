from rest_framework import serializers
from ..models import Order
from offers_app.models import Offer, OfferDetails
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404


User = get_user_model()

class OrdersSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = [
            'id',
            'customer_user',
            'business_user',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type',
            'status',
            'created_at',
            'updated_at'
        ]


class OrderCreateSerializer(serializers.ModelSerializer):
    offer_detail_id = serializers.IntegerField(write_only=True)   # comes in, never shown

    class Meta:
        model = Order
        fields = [
            'id',
            'customer_user',
            'business_user',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type',
            'status',
            'created_at',
            'updated_at',
            'offer_detail_id'
            ]
        read_only_fields = [
            'id',
            'customer_user',
            'business_user',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type',
            'status',
            'created_at',
            'updated_at'
            ]

    def create(self, validated_data):
        offerDetail_id = validated_data.pop('offer_detail_id')
        offer_detail = get_object_or_404(OfferDetails, id=offerDetail_id)
        new_order = Order.objects.create(
            title=offer_detail.title,
            revisions=offer_detail.revisions,
            delivery_time_in_days=offer_detail.delivery_time_in_days,
            price=offer_detail.price,
            features=offer_detail.features,
            offer_type=offer_detail.offer_type,
            business_user=offer_detail.offer.user,
            customer_user=validated_data['customer_user']
        )
        return new_order


class OrderPatchSerializer(serializers.ModelSerializer):

    class Meta:
        model = Order
        fields = [
            'id',
            'customer_user',
            'business_user',
            'title',
            'revisions',
            'delivery_time_in_days',
            'price',
            'features',
            'offer_type',
            'status',
            'created_at',
            'updated_at'
        ]

    def validate(self, data):
        if set(self.initial_data) - {'status'}:
            raise serializers.ValidationError("Only the status can be updated.")
        return data