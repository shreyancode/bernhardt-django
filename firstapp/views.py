from django.shortcuts import render, redirect

# import
from django.http import HttpResponse
from .models import Posts
from .forms import CreateBlogPostForm

# Create your views here.

def first_view(request):
    return HttpResponse("Hello world!! this if first view")


def profile_view(request, id):
    return HttpResponse(f'This is profile view. {id}')


def html_view(request):
    message = 'Welcome to template'
    return render(request, 'firstapp/index.html', {"message": message})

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
