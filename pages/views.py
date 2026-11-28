from django.views.generic import TemplateView
from django.shortcuts import HttpResponse, render

class HomePageView(TemplateView): # Class based Views - Inheritance (OOP)
    template_name = "pagesTemplates/home.html"

class AboutPageView(TemplateView):
    template_name = "pagesTemplates/about.html"


# Funciton Based Views
def contact_page(request):
    contact_info = {
        "name": "Isaac",
        "address": "Something 444, CA",
        "email": "iangulo@gmail.com"
    }
    return render(request, "pagesTemplates/contact.html", contact_info)