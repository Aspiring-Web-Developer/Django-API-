from django.urls import path
from .views import *

urlpatterns = [
    path('book/',Book_Api.as_view()),
    path('Bookedit/<int:Book_id>/',Book_Edit.as_view()),
    path('bookfil/',filter_books)
]