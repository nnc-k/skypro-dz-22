from django import forms

from catalog.models import Product


class ProductForm(forms.ModelForm):
    """Форма для добавления нового товара."""

    class Meta:
        model = Product
        fields = ["name", "description", "image", "category", "price"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }
