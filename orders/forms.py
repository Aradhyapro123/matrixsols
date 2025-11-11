# orders/forms.py
from django import forms
from .models import TopupOrder

class TopupOrderForm(forms.ModelForm):
    class Meta:
        model = TopupOrder
        fields = ['game_uid', 'amount', 'payment_utr', 'payment_screenshot']
