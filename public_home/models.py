from django.db import models
from django_tenants.models import TenantMixin,DomainMixin

# Create your models here.
class Client(TenantMixin):
    Name=models.CharField(max_length=20)
    Email=models.EmailField(blank=True)
    password=models.CharField(max_length=128, null=True, blank=True, default='')
    paid_until = models.DateField(null=True,blank=True) 
    on_trial = models.BooleanField(default=True)
    created_on = models.DateField(auto_now_add=True)
    auto_create_schema=True

class Domain(DomainMixin):
    pass