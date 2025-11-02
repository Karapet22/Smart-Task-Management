from django.shortcuts import render, redirect
from django.views.generic import View
from django.http import HttpRequest, HttpResponse
from typing import Any
from .models import Contacts
from .forms import ContactForm

class HomeListView(View):
    template_name = "index.html"

    def get(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        contacts = Contacts.objects.all()
        form = ContactForm()
        context = {
            'contacts': contacts,
            'form': form
        }
        return render(request, self.template_name, context)

    def post(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        form = ContactForm(request.POST)
        contacts = Contacts.objects.all()

        if form.is_valid():
            form.save()
            return redirect("/")
        else:
            context = {
                'contacts': contacts,
                'form': form
            }
            return render(request, self.template_name, context)
