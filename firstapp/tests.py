from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Posts


class CreatePostTests(TestCase):
    def test_create_post_assigns_owner(self):
        user = get_user_model().objects.create_user(username='tester', password='secret123')
        self.client.login(username='tester', password='secret123')

        response = self.client.post(
            reverse('create_post'),
            {
                'author': 'Jane Doe',
                'category': 'T',
                'title': 'Test Post',
                'image_url': 'https://example.com/image.png',
                'status': 'draft',
                'content': 'A test post body',
                'slug': 'test-post',
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(Posts.objects.filter(title='Test Post').exists())
        post = Posts.objects.get(title='Test Post')
        self.assertEqual(post.owner, user.username)
