from django import forms
from .models import Customer

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['account_id', 'name', 'phone_number', 'plan', 'email']
