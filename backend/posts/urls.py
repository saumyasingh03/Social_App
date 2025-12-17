from django.urls import path
from .views import PostListCreateView, PostDetailView, toggle_like

urlpatterns = [
    path('', PostListCreateView.as_view(), name='posts_list_create'),
    path('<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('<int:pk>/like/', toggle_like, name='post_toggle_like'),
]