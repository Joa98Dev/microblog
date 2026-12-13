from django.db import models
from django.urls import reverse # Useful for generating URLs later

class Post(models.Model):
    # The title of the blog post, limited to 200 characters
    title = models.CharField(max_length=200)
    # The main content of the post. TextField is for long text without a limit.
    content = models.TextField()
    # Automatically set the date when the post is first created
    created_at = models.DateTimeField(auto_now_add=True)
    # Boolean flag to control if a post is publicly visible
    published = models.BooleanField(default=True)

    class Meta:
        # Order posts by creation date, newest first
        ordering = ['-created_at']

    def __str__(self):
        # This is what shows up in the Django admin and shell
        return self.title

    # Optional but good practice: a method to get the URL for a specific post
    def get_absolute_url(self):
        return reverse('post_detail', args=[str(self.id)])
