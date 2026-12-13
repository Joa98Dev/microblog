from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Columns to show in the list view
    list_display = ('title', 'created_at', 'published')
    # Add a filter sidebar for the 'published' status
    list_filter = ('published',)
    # Add a search box to search by title
    search_fields = ('title',)
