from django.urls import path
from .views import *
from .api_views import *

app_name = 'blog'

urlpatterns = [
    path('', PostListView.as_view(), name = 'Home'),
    path('user_posts/<str:username>/', UserPostListView.as_view(), name = 'user_posts'),
    path('post/<int:pk>/', PostDetailView.as_view(), name = 'post_detail'), #kda 3yz l route yb2a 
    #esm l model wl primary key bta3o eli hwa int
    path('post/create', PostCreateView.as_view(), name = 'post_create'),
    path('post/<int:pk>/update', PostUpdateView.as_view(), name = 'post_update'),
    path('post/<int:pk>/delete', PostDeleteView.as_view(), name = 'post_delete'),
    path('post_list_api', PostList.as_view(), name = 'post_list_api'),
    path('post_detail_api/<int:pk>', post_detail, name = 'post_detail_api'),


]

#wna bktb fl redirect lazm 'app_name:views' name w brdo fl url tag fl template