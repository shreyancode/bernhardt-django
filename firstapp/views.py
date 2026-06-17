from django.shortcuts import render

# import
from django.http import HttpResponse

# Create your views here.

def first_view(request):
    return HttpResponse("Hello world!! this if first view")


def profile_view(request, id):
    return HttpResponse(f'This is profile view. {id}')


def html_view(request):
    message = 'Welcome to template'
    return render(request, 'firstapp/index.html', {"message": message})