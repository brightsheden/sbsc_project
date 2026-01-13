from rest_framework.decorators import APIView
from rest_framework.response import Response
from rest_framework import status
from base.serializers import RuleCheckRequestSerializer,RuleCheckResponseSerializer
from core.rules import RuleRegistry

from base.models import Order

# Create your views here.


class RuleCheckView(APIView):
    """
    API endpoint to check rules against an order
    POST /rules/check/
    """

    def post(self, request):
        try:

            serializer = RuleCheckRequestSerializer(data=request.data)
            
            if not serializer.is_valid():
                return Response(
                    serializer.errors,
                    status=status.HTTP_400_BAD_REQUEST
                )

            order_id = serializer.validated_data['order_id']
            rule_names = serializer.validated_data['rules']

            order = Order.objects.get(id=order_id)
            if not order:
                return Response({"error": f"Order with id {order_id} not found"},
                                status=status.HTTP_404_NOT_FOUND)
           
            details = {}
            for rule_name in rule_names:
                rule_class = RuleRegistry.get_rule(rule_name)
                
                if rule_class is None:
                    return Response(
                        {"error": f"Rule '{rule_name}' not found"},
                        status=status.HTTP_400_BAD_REQUEST
                    )
                
            
                result = rule_class.check(order)
                details[rule_name] = result

            
            passed = all(details.values())

            response_data = {
                "passed": passed,
                "details": details
            }
            response_serializer = RuleCheckResponseSerializer(response_data)

            return Response(response_serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
