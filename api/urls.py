from django.urls import path, include

from .api_views import (
    students_list, student_detail, 
    student_create, student_delete,
    student_update
)
from api import generic_views


urlpatterns = [
    path('', include('api.yasg')),
    path('auth/', include('api.auth.urls')),
    
    # <----> Students CRUD FBV <---->
    # path('students/', students_list),
    # path('students/create/', student_create),
    # path('students/detail/<int:pk>/', student_detail),
    # path('students/update/<int:pk>/', student_update),
    # path('students/delete/<int:pk>/', student_delete),

    # <----> Students CRUD CBV <---->
    path('students/', generic_views.StudentListCreateView.as_view()),
    path('students/<int:pk>/', generic_views.StudentDetailView.as_view()),

    # <----> Groups CRUD <---->

]
