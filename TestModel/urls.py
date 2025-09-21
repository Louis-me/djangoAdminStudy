from django.urls import path

from . import views
from .views import BookAdd, BookList, BookDetail, BookEdit, BookDelete,PublishList,PublishAdd

urlpatterns = [
    path('book/', BookList.as_view(), name='book_list'),
    # path("event_add/", views.event_add, name="event_add"),
    path('book/add/', BookAdd.as_view(), name='book_add'),
    path('book/edit/<int:pk>/', BookEdit.as_view(), name='book_edit'),
    path('book/<int:pk>/', BookDetail.as_view(), name='book_detail'),
    path('book/delete/<int:pk>/', BookDelete.as_view(), name='book_delete'),  # 新增删除路径
    path("publish_add/",PublishAdd.as_view() , name="publish_add"),
    path("publish/", PublishList.as_view(), name="publish_list"),


# Author URLs
    path('authors/', views.AuthorList.as_view(), name='author_list'),
    path('author/<int:pk>/', views.AuthorDetail.as_view(), name='author_detail'),
    path('author/new/', views.AuthorCreate.as_view(), name='author_new'),
    path('author/<int:pk>/edit/', views.AuthorUpdate.as_view(), name='author_edit'),
    path('author/<int:pk>/delete/', views.AuthorDelete.as_view(), name='author_delete'),


]