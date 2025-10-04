from django.urls import path
from .views import (
    RegisterView, LoginView, logout_view,
    BookListView, BookDetailView, BookCreateView,
    BookUpdateView, BookDeleteView, MyBooksView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', logout_view, name='logout'),
    path('', BookListView.as_view(), name='book_list'),
    path('books/', MyBooksView.as_view(), name='my_books'),
    path('books/add/', BookCreateView.as_view(), name='book_add'),
    path('books/<int:pk>/', BookDetailView.as_view(), name='book_detail'),
    path('books/<int:pk>/edit/', BookUpdateView.as_view(), name='book_edit'),
    path('books/<int:pk>/delete/', BookDeleteView.as_view(), name='book_delete'),
]
