from django import forms
from .models import Products


class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fielts=['product_name','description','price','category',
            'product_image','owner','phone_number','address']







