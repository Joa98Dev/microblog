from django.views.generic import ListView, DetailView
from .models import Post

class PostListView(ListView):
    model = Post
    # Only show posts where published=True
    queryset = Post.objects.filter(published=True)
    # The default template name would be 'blog/post_list.html', we'll keep that.
    context_object_name = 'posts' # The name we'll use in the template

class PostDetailView(DetailView):
    model = Post
    # The default template name would be 'blog/post_detail.html'
    context_object_name = 'post'
