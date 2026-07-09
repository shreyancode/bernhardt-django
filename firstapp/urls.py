from django.urls import path
from . import views
from django.contrib.auth.views import PasswordChangeDoneView,PasswordChangeView
urlpatterns = [
    path('', views.index_view, name='html_view'),
    # path('home/', views.first_view, name='first_view'),
    path('profile/', views.profile_view, name='profile_view'),
    path("create_post/", views.create_post, name="create_post"),
    path("all_post/", views.get_post_view, name="all_post"),
    path("post/<int:post_id>/", views.post_detail_view, name="post_detail"),
    path("my_post/", views.my_posts, name="my_post"),
    path('signup/', views.signup_view,  name="signup"),
    path('login/', views.login_view,  name="login"),
    path('logout/', views.logout_view,  name="logout"),
    path( "password_change/",PasswordChangeView.as_view(template_name="firstapp/password_change.html"),name="password_change"),
    path( "password_change_done/",PasswordChangeDoneView.as_view(template_name="firstapp/password_change_done.html"),name="password_change_done"),
    path("delete/<int:post_id>/", views.delete_post, name="delete"),
    path("update/<int:post_id>/", views.update_post, name="update"),
    
]