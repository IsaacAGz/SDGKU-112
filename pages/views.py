from django.views.generic import TemplateView

class HomePageView(TemplateView): # Class based Views - Inheritance (OOP)
    template_name = "pagesTemplates/home.html"

class AboutPageView(TemplateView):
    template_name = "pagesTemplates/about.html"