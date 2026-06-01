from django import forms
from .models import MoneyTransaction


class TransactionForm(forms.ModelForm):

    class Meta:

        model = MoneyTransaction

        fields = [
            'user',
            'transaction_type',
            'category',
            'amount',
            'description',
            'transaction_date'
        ]

        widgets = {
            'transaction_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 3, 'class': 'form-control'}
            ),
            'amount': forms.NumberInput(
                attrs={'class': 'form-control'}
            ),
        }