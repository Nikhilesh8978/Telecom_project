from django.db import models

class Customer(models.Model):
    account_id = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    plan = models.CharField(max_length=50)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.account_id})"
