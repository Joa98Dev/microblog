from django.urls import path
from . import views

urlpatterns = [
    # The root of the app (e.g., /blog/) will show the list
    path('', views.PostListView.as_view(), name='post_list'),
    # A URL like /blog/1/ will show the detail for the post with id=1
    path('<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
]
