from django.forms import ModelForm
from .models import Contacts
from django import forms


class ContactForm(ModelForm):
    class Meta:
        model = Contacts
        fields = "__all__"
        
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("Password")
        again_password = cleaned_data.get("Again_Password")

        if password and again_password and password != again_password:
            raise forms.ValidationError("Գաղտնաբառերը չեն համընկնում։")
        return cleaned_data