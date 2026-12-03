from django.shortcuts import render, get_object_or_404
from .models import Post

def home(request):
    return render(request, "News/index.html")

def post_list(request):
    posts = Post.objects.all().order_by("-id")
    return render(request, "News/posts.html", {"posts": posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, "News/post_detail.html", {"post": post})
