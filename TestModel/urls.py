from django.urls import path

from . import views
from .views import BookAdd, BookList, BookDetail, BookEdit, BookDelete

urlpatterns = [
    path('book/', BookList.as_view(), name='book_list'),
    # path("event_add/", views.event_add, name="event_add"),
    path('book/add/', BookAdd.as_view(), name='book_add'),
    path('book/edit/<int:pk>/', BookEdit.as_view(), name='book_edit'),
    path('book/<int:pk>/', BookDetail.as_view(), name='book_detail'),
    path('book/delete/<int:pk>/', BookDelete.as_view(), name='book_delete'),  # 新增删除路径
]