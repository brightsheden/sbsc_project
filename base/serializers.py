from rest_framework import serializers
from base.models import Order


class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'total', 'items_count', 'created_at']


class RuleCheckRequestSerializer(serializers.Serializer):
    order_id = serializers.IntegerField()
    rules = serializers.ListField(
        child=serializers.CharField(),
        allow_empty=False
    )

    def validate_order_id(self, value):
        if not Order.objects.filter(id=value).exists():
            raise serializers.ValidationError(f"Order with id {value} does not exist")
        return value


class RuleCheckResponseSerializer(serializers.Serializer):
    passed = serializers.BooleanField()
    details = serializers.DictField()