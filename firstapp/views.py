from django.shortcuts import render, redirect

# import
from django.http import HttpResponse
from .models import Posts 
from .forms import CreateBlogPostForm, SignupForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.

@login_required
def index_view(request):
    posts = Posts.objects.all()
    user = request.user
    return render(request, 'firstapp/index.html', {"posts": posts, "user": user})

@login_required(login_url='login')
def create_post(request):
    #CRUD
    if request.method=="POST":
        form = CreateBlogPostForm(request.POST)
        
        if form.is_valid():
            post = form.save(commit=False)
            post.owner = request.user.username
            post.save()
            messages.success(request, "post created sucessfully")
            return redirect('html_view')
    else:
        form = CreateBlogPostForm()
    
    return render(request, "firstapp/create_post.html", {"post": form})


def get_post_view(request):
    posts = Posts.objects.all()

    return render(request, "firstapp/all_post.html", {"posts": posts})

@login_required
def profile_view(request):
    
    return render(request, "firstapp/profile.html")

from django.shortcuts import get_object_or_404

def post_detail_view(request, post_id):
    post = get_object_or_404(Posts, id=post_id)

    return render(request, "firstapp/post_detail.html", {"post": post})

from django.contrib.auth.models import User
from .forms import SignupForm

from django.contrib.auth import login, authenticate, logout

def signup_view(request):
    if request.method=="POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'], 
                password=form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request,"account created sucessfully")
            return redirect('html_view')
    else:
        form = SignupForm()
        
    return render(request, 'signup.html',
                   {"form": form})

def login_view(request):
    if request.method=="POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            messages.success(request,"login sucessfully")
            return redirect('html_view')
        else:
            messages.error(request, 'incorrect username or password')
            return render(request, 'login.html')
        
    return render(request, 'login.html')

   


def logout_view(request):
    if request.method=="POST":
        logout(request)
        messages.success(request,"logged out successfully")
        return redirect("login")
from .models import Posts
    
def delete_post(request,post_id):
        post = get_object_or_404(Posts,id=post_id)

        if post:
            post.delete()
            return redirect('html_view')
    

def update_post(request,post_id):
    post = get_object_or_404(Posts,id=post_id)
    if request.method=="POST":
        post = CreateBlogPostForm(request.POST,instance=post)
        
        if post.is_valid():
            post.save()
            messages.success(request,"post updated sucessfully")
            return redirect('html_view')
    else:
        post = CreateBlogPostForm(instance=post)
    
    return render(request, "firstapp/update_post.html", {"post": post})
    
 
@login_required
def my_posts(request):
    post = Posts.objects.filter(owner=request.user)
    

    return render(request,'firstapp/my_posts.html',{"posts":post})    
    