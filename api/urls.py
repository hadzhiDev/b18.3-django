from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .api_views import (
    students_list, student_detail, 
    student_create, student_delete,
    student_update
)
from api import generic_views
from api import viewsets


router = DefaultRouter()
router.register("students", viewsets.StudentViewSet, basename="students")
router.register("groups", viewsets.GroupViewSet, basename="groups")
router.register("teachers", viewsets.TeacherViewSet, basename="teachers")


urlpatterns = [
    path('', include('api.yasg')),
    path('', include(router.urls)),
    path('auth/', include('api.auth.urls')),
    
    # <----> Students CRUD FBV <---->
    # path('students/', students_list),
    # path('students/create/', student_create),
    # path('students/detail/<int:pk>/', student_detail),
    # path('students/update/<int:pk>/', student_update),
    # path('students/delete/<int:pk>/', student_delete),

    # <----> Students CRUD CBV (Generics) <---->
    # path('students/', generic_views.StudentListCreateView.as_view()),
    # path('students/<int:pk>/', generic_views.StudentDetailView.as_view()),

    # <----> Groups CRUD <---->

]
