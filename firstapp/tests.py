from django.test import TestCase
from django.contrib.auth.models import User
from .forms import SignupForm


class SignupFormTests(TestCase):
    def test_duplicate_username_is_rejected(self):
        User.objects.create_user(username='existing', password='password123')

        form = SignupForm(data={
            'username': 'existing',
            'password': 'password123',
            'confirm_password': 'password123',
        })

        self.assertFalse(form.is_valid())
        self.assertIn('this username already exists', form.errors['username'][0])
