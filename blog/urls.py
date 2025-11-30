from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
    path('blog/', views.post_list, name='post_list'),
    path('blog/create/', views.post_create, name='post_create'),
    path('blog/<slug:slug>/', views.post_detail, name='post_detail'),
    path('blog/<slug:slug>/edit/', views.post_update, name='post_update'),
    path('blog/<slug:slug>/delete/', views.post_delete, name='post_delete'),
    path('blog/<slug:slug>/like/', views.post_like, name='post_like'),
    path('category/<slug:slug>/', views.category_posts, name='category'),
    path('tag/<slug:tag_slug>/', views.tag_posts, name='tag'),
]
