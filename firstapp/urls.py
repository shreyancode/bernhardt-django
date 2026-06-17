from django.urls import path
from . import views
urlpatterns = [
    path('home/', views.first_view, name='first_view'),
    path('profile/<int:id>', views.profile_view, name='profile'),
    path('html/', views.html_view, name='html_view'),
    path("create_post/", views.create_post, name="create_post"),
]