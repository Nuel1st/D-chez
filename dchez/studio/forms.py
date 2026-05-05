from django import forms
from .models import Client
from .models import Measurement
from .models import Order

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'phone', 'address']

class MeasurementForm(forms.ModelForm):
    class Meta:
        model = Measurement
        fields = ['chest', 'waist', 'hip', 'shoulder', 'length']


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            'client',
            'style_name',
            'description',
            'reference_image',
            'price',
            'deadline',
        ]