from decimal import Decimal
from rest_framework import serializers
from .models import Item


class ItemSerializer(serializers.ModelSerializer):
    item_name = serializers.CharField(max_length=150, trim_whitespace=True)
    item_price = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=Decimal("0.00"))

    class Meta:
        model = Item
        fields = ("id", "item_name", "item_price", "created_at")
        read_only_fields = ("id", "created_at")
