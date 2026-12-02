from django.views.generic import TemplateView
from django.shortcuts import render

class HomePageView(TemplateView): # Class based Views - Inheritance (OOP)
    template_name = "pagesTemplates/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(context)
        context["name"] = "Isaac Angulo"
        context["email"] = "test@email.com"
        context["address"] = "444 Stree, CA 95555"
        print(context)
        return context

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