from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Post


class PostViewTests(TestCase):
    def setUp(self):
        self.author = get_user_model().objects.create_user(
            username="author",
            password="test-password",
        )
        self.post = Post.objects.create(
            author=self.author,
            title="Тестовый пост",
            text="Текст тестового поста",
        )

    def test_post_list_contains_post(self):
        response = self.client.get(reverse("blog:post_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тестовый пост")

    def test_post_detail_contains_post_text(self):
        response = self.client.get(
            reverse("blog:post_detail", kwargs={"pk": self.post.pk})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Тестовый пост")
        self.assertContains(response, "Текст тестового поста")
