from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'phone_number', 'delivery_address', 'state', 'quantity']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-300 rounded-lg mb-4', 'placeholder': 'Enter your full name'}),
            'phone_number': forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-300 rounded-lg mb-4', 'placeholder': 'Phone Number (WhatsApp preferred)'}),
            'delivery_address': forms.Textarea(attrs={'class': 'w-full p-3 border border-gray-300 rounded-lg mb-4', 'rows': 3, 'placeholder': 'Full House Address & Nearest Bus Stop'}),
            # Changed to TextInput
            'state': forms.TextInput(attrs={'class': 'w-full p-3 border border-gray-300 rounded-lg mb-4', 'placeholder': 'Enter your State (e.g., Kano, Enugu, Rivers)'}),
            'quantity': forms.NumberInput(attrs={'class': 'w-full p-3 border border-gray-300 rounded-lg mb-4', 'min': '1', 'id': 'qty-selector'}),
        }