from django import forms 
from.models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["title",   "comment",    "description",   "stock_count",   "image",   "has_stock",  "price"]

        