from django.db import models

# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    accountnumber = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    queue_id = models.CharField(max_length=5, unique=True, default='TEMP1')
    group_number = models.CharField(max_length=5, default='TEMP1')
