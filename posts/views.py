from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from django.urls import reverse_lazy
from .models import Post
from django.contrib.auth.models import User

# Create your views here
class PostListView(ListView): # Get Request -> List
    # template_name attribute renders a specific html
    template_name = "postTemplates/list.html"

    #model attribute let django know from which mdel (table) we want to retrieve the data
    model = Post

    # context_object_name attribute allows us to change the key name of the context to call it inside the templates
    context_object_name = "posts"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        #print(context)
        return context

class PostDetailView(DetailView):
    template_name = "postTemplates/details.html"
    model = Post
    context_object_name = "post"


class PostCreateView(CreateView):
    template_name = "postTemplates/new.html"
    model = Post
    fields = ["title", "subtitle", "body"]

    def form_valid (self, form):
        form.instance.author = User.objects.first()
        return super().form_valid(form)

class PostUpdateView(UpdateView):
    template_name = "postTemplates/edit.html"
    model = Post
    fields = ["title", "subtitle", "body"]

class PostDeleteView(DeleteView):
    template_name = "postTemplates/delete.html"
    model = Post
    success_url = reverse_lazy("post_list")


     
    