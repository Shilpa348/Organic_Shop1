from django.forms import ModelForm
from .models import User,Products

class UserForm(ModelForm):
    class Meta:
        model=User
        fields='__all__'

class ProductsForm(ModelForm):
    class Meta:
        model= Products
        fields='__all__'