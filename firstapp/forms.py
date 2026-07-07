from django import forms
from .models import Posts

class CreateBlogPostForm(forms.ModelForm):

    class Meta:
        model = Posts
        fields = ["author", "category", "title", 
                  "image_url", "status", "content", "slug"]
        
        widgets={
            "author": forms.TextInput(attrs={
                "placeholder" : "Enter author name",
                "max_length": 30,
                "class" : "form-control"
            }),
            "category": forms.Select(attrs={
                "placeholder": "Select"
            }),

            "title": forms.TextInput(attrs={
                "placeholder": "Enter Post title"
            }),
            "image_url": forms.URLInput(attrs={"placeholder": "image.com"
            }),
            "status": forms.TextInput(),

            "content": forms.Textarea(attrs={
                "placeholder": "enter post content",
                "row": 2,
                "max_length": 1000,
            }),

            "slug": forms.TextInput(attrs={"placeholder": "Enter post Slug"
            })


            # <input type="text" placeholder="enter author name">
        }


from django.contrib.auth.models import User

class SignupForm(forms.ModelForm):
    username = forms.CharField(widget=forms.TextInput, required=True)
    password = forms.CharField(widget=forms.PasswordInput, required=True, min_length=8, help_text='password must be 8 characters long')
    confirm_password = forms.CharField(widget=forms.PasswordInput, required=True)

    class Meta:
        model = User
        fields = ['username', 'password', 'confirm_password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Password didn't match.")

        return cleaned_data

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not username:
            return username

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("this username already exists")

        return username

        return username
        
       