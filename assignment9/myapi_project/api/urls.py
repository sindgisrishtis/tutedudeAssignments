from django.urls import path
from .views import HelloWorldView, PostListCreateView, PostDetailView

urlpatterns = [
    path('hello/', HelloWorldView.as_view(), name='hello-world'),
    path('posts/', PostListCreateView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
]
