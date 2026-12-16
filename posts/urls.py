from django.urls import path
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    PostDraftListView,
    PostArchivedListView,
    PostView
)

urlpatterns = [
    path("list/", PostListView.as_view(), name="post_list"),
    path("<int:pk>", PostView.as_view(), name="post_detail"),
    path("new/", PostCreateView.as_view(), name="post_new"),
    path("edit/<int:pk>", PostUpdateView.as_view(), name="post_edit"),
    path("delete/<int:pk>", PostDeleteView.as_view(), name="post_delete"),
    path("drafts/", PostDraftListView.as_view(), name="post_drafts"),
    path("archived/", PostArchivedListView.as_view(), name="post_archived")
]

