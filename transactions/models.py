from django.db import models
from django.conf import settings
from django.utils import timezone

class transaction(models.Model):
    user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE,
    
    )
    amount= models.DecimalField(max_digits=244,decimal_places=2)
    TYPE_CHOICE=[
        ('IN','income'),
        ('EX','expense'),
    ]
    transaction= models.CharField(max_length=2,choices=TYPE_CHOICE)
    date = models.DateField(auto_now_add=True)
    category=models.CharField(max_length=244,default='general')