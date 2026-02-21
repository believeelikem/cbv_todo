from django.shortcuts import render
from .forms import PostForm
from django.views.generic import ListView
from django.views.generic import DetailView
from .models import Post

    
class PostListView( ListView):
    model = Post
    template_name = "main/home.html"
    context_object_name = "tasks"

    
class PostDetailView(DetailView):
    model = Post
    template_name = "main/detail.html"
    context_object_name = "task"
    
    
    

    

    
    
    
    
    