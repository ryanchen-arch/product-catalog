from django import forms
from .models import Category, Tag


# Form for searching products by description, category, and tags
class ProductSearchForm(forms.Form):
    search = forms.CharField(
        required=False,
        label='Search Description'
    )

    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        required=False,
        empty_label='All Categories'
    )

    tags = forms.ModelMultipleChoiceField(
        queryset=Tag.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )