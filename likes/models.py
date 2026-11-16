from django.db import models
from django.contrib.auth.models import User
from posts.models import Post

class Like(models.Model):
    "Лайки которые может ставить пользователь под постами"
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['author', 'post'], name='unique_author_post_like')
        ]

    def __str__(self):
        return self.author.username
