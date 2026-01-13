from django.urls import path
from base.api import RuleCheckView

urlpatterns = [
     path('rule-check/', RuleCheckView.as_view(), name='rule-check'),
]
   
