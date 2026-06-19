from django.shortcuts import render, redirect

# import
from django.http import HttpResponse
from .models import Posts
from .forms import CreateBlogPostForm

# Create your views here.


def index_view(request):
    posts = Posts.objects.all()
    return render(request, 'firstapp/index.html', {"posts": posts})

def create_post(request):
    #CRUD
    if request.method=="POST":
        post = CreateBlogPostForm(request.POST)
        
        if post.is_valid():
            post.save()
            return redirect('html_view')
    else:
        post = CreateBlogPostForm()
    
    return render(request, "firstapp/create_post.html", {"post": post})


def get_post_view(request):
    posts = Posts.objects.all()

    return render(request, "firstapp/all_post.html", {"posts": posts})


def profile_view(request):
    message ="my profile picture"
    return render(request, "firstapp/profile.html", {"message" : message})

from django.shortcuts import get_object_or_404

def post_detail_view(request, post_id):
    post = get_object_or_404(Posts, id=post_id)

    return render(request, "firstapp/post_detail.html", {"post": post})
    