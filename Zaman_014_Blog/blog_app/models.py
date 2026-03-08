from django.db import models
from django.contrib.auth.models import AbstractUser


class BlogUserModel(AbstractUser):

    ROLE_CHOICES = (
        ('Author','Author'),
        ('Viewer','Viewer')
    )

    display_name=models.CharField(max_length=100, null=True)

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)


class CategoryModel(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class PostModel(models.Model):

    title = models.CharField(max_length=200)

    content = models.TextField()

    category = models.ForeignKey(CategoryModel,on_delete=models.CASCADE)

    author = models.ForeignKey(BlogUserModel,on_delete=models.CASCADE)

    views = models.IntegerField(default=0)

    likes = models.IntegerField(default=0)

    published_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class CommentModel(models.Model):

    post = models.ForeignKey(PostModel,on_delete=models.CASCADE)

    author = models.ForeignKey(BlogUserModel,on_delete=models.CASCADE)

    content = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)