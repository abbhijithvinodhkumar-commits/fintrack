from django import forms
from .models import transaction

class transactionform(forms.ModelForm):
    transaction = forms.ChoiceField(
        choices=[("IN", "Income"), ("EX", "Expense")],
        widget=forms.RadioSelect,
    )
    class Meta:
        
        model= transaction
        fields = ['amount', 'transaction', 'category']