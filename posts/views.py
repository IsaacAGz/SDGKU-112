from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic.detail import SingleObjectMixin

from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    FormView,
    View
)

from django.urls import reverse_lazy, reverse
from .models import Post, Status, Comment
from .forms import CommentForm

# Create your views here
class PostListView(ListView): # Get Request -> List
    # template_name attribute renders a specific html
    template_name = "postTemplates/list.html"

    #model attribute let django know from which mdel (table) we want to retrieve the data
    model = Post

    # context_object_name attribute allows us to change the key name of the context to call it inside the templates
    context_object_name = "posts"

    def get_queryset(self):
        status = Status.objects.get(name="Published")
        return Post.objects.filter(status=status).order_by("created_on")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status"] = "Published"
        return context

class PostDetailView(DetailView):
    template_name = "postTemplates/details.html"
    model = Post
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = CommentForm()
        context["comments"] = self.object.comments.all()
        return context


class PostCreateView(LoginRequiredMixin, CreateView):
    template_name = "postTemplates/new.html"
    model = Post
    fields = ["title", "subtitle", "body", "status"]

    def form_valid (self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    template_name = "postTemplates/edit.html"
    model = Post
    fields = ["title", "subtitle", "body", "status"]

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    template_name = "postTemplates/delete.html"
    model = Post
    success_url = reverse_lazy("post_list")

    def test_func(self):
        post = self.get_object()
        return self.request.user == post.author

class PostDraftListView(ListView):
    template_name = "postTemplates/list.html"
    model = Post
    context_object_name = "posts"

    def get_queryset(self):
        status = Status.objects.get(name="Draft")
        return Post.objects.filter(status=status, author=self.request.user).order_by("created_on")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status"] = "My Drafts"
        return context

class PostArchivedListView(ListView):
    template_name = "postTemplates/list.html"
    model = Post
    context_object_name = "posts"

    def get_queryset(self):
        status = Status.objects.get(name="Archived")
        return Post.objects.filter(status=status, author=self.request.user).order_by("created_on")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status"] = "My Archived Posts"
        return context

class PostView(View):
    def get(self, request, *args, **kwargs):
        view = PostDetailView.as_view()
        return view(request, *args, **kwargs)

class PostCommentFormView(SingleObjectMixin, FormView):
    template_name = "postsTemplates/detail.html"
    form_class = CommentForm
    model = Post

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        return super().post(request, *args, **kwargs)

    def form_valid(self, form):
        comment = form.save(commit=False)
        comment.author = self.request.user
        comment.save()

        comment.post.add(self.object)
        return super().form_valid(form)

    def get_success_url(self):
        return reverse("post_detail", kwargs={"pk":self.object.pk})

