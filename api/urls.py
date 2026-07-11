from django.urls import path, include

from .api_views import (
    students_list, student_detail, 
    student_create, student_delete,
    student_update
)


urlpatterns = [
    path('', include('api.yasg')),
    path('auth/', include('api.auth.urls')),
    
    # <----> Students CRUD <---->
    path('students/', students_list),
    path('students/create/', student_create),
    path('students/detail/<int:pk>/', student_detail),
    path('students/update/<int:pk>/', student_update),
    path('students/delete/<int:pk>/', student_delete),

    # <----> Groups CRUD <---->

]
