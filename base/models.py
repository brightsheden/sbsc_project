from django.db import models
from core.models import BaseDBModel


# Create your models here.




class Order(BaseDBModel):
    total = models.DecimalField(decimal_places=2, max_digits=11, default=0.0)
    items_count = models.PositiveIntegerField()

    def __str__(self):
        return f"order #{self.id}, total {self.total}"
    
    

