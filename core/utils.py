from base.models import Order
import logging

logger = logging.getLogger(__name__)


def populate_order_():
    """ populate orders """

    Order.objects.all().delete()

    orders = [
            Order(total=150.00, items_count=3),  
            Order(total=75.50, items_count=1), 
            Order(total=200.00, items_count=5),
        ]


    Order.objects.bulk_create(orders)
    logger.info("Populated %d orders", len(orders))
    print("Populated %d orders", len(orders))


    for order in Order.objects.all():
            logger.info(f"  - {order}")
            print(f"  - {order}")
