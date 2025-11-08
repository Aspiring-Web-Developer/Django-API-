from django.urls import path
from .views import *

urlpatterns =[
    path('Student/',Student_API.as_view()),
    path('Edit/<int:stu_id>/',Student_Edit.as_view()),
    path('annotate/',Annotate)
]