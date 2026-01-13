from django.core.management import BaseCommand
from core.utils import populate_order_


class Command(BaseCommand):
    help = "Populate orders"

    def handle(self, *args, **kwargs):
        populate_order_()

        
        