from django.urls import path
from .views import PostListView,PostDetailView,BlogCreateView,BlogUpdateView,BlogDeleteView



urlpatterns=[
    path('delete/<int:pk>/',BlogDeleteView.as_view(),name='post_delete'),
    path('post/new/',BlogCreateView.as_view(),name='post_new'),
    path('edit/<int:pk>/',BlogUpdateView.as_view(),name='post_edit'),
    path('',PostListView.as_view(),name='home'),
    path('post/<int:pk>/',PostDetailView.as_view(),name='detail')
]