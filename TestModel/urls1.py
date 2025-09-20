from django.urls import path

from . import views1

urlpatterns = [
    path("book/", views1.book_list, name="book_list"),
    path("event_add/", views1.event_add, name="event_add"),
    path("book_add/", views1.book_add, name="book_add"),
    path("book_edit/<int:book_id>/", views1.book_edit, name="book_edit"),
    path("book_detail/<int:book_id>/", views1.book_detail, name="book_detail"),
    path("book_delete/<int:book_id>/", views1.book_delete, name="book_delete"),
]