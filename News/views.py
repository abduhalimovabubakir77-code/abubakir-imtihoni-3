from django.shortcuts import render, get_object_or_404
from .models import Post

def home(request):
    return render(request, 'index.html')

def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts.html', {'posts': posts})

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'post_detail.html', {'post': post})