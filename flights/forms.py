# flights/forms.py
from django import forms
from .models import Flight

class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = ['name', 'type', 'price']

    def clean_precio(self):
        precio = self.cleaned_data.get('price')
        if precio <= 0:
            raise forms.ValidationError("El precio debe ser mayor que 0.")
        return precio
