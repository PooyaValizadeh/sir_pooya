from django.urls import path, re_path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.PostListView.as_view(), name='home'),
    re_path(r'^post/(?P<slug>.+)/$', views.PostDetailView.as_view(), name='post_detail'),
    re_path(r'^category/(?P<slug>.+)/$', views.CategoryListView.as_view(), name='category'),
    re_path(r'^tag/(?P<slug>.+)/$', views.TagListView.as_view(), name='tag'),
    path('search/', views.search, name='search'),
    re_path(r'^page/(?P<slug>.+)/$', views.page_detail, name='page_detail'),
    path('about/', views.about, name='about'),
]