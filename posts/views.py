from django.views.generic import TemplateView
from django.shortcuts import render

# Create your views here.
class PostsPageView(TemplateView):
    template_name = "pagesTemplates/posts.html"