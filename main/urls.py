from django.urls import path

from main.views import (
    main, about, 
    student_detail, update_student, create_student,
    group_detail, update_group, create_group
)



urlpatterns = [
    path("", main, name='main'),
    path("about/", about),

    # ----- Students -----
    path("student-create/", create_student, name="create_student"),
    path("student-detail/<int:id>/", student_detail, name="student_detail"),
    path('student-update/<int:id>/', update_student, name='update_student'),

    # ----- Teachers -----
    # path("teacher-create/", create_student, name="create_student"),
    # path("teacher-detail/<int:id>/", student_detail, name="student_detail"),
    # path('teacher-update/<int:id>/', update_student, name='update_student'),

    # ----- Group -----
    path("group-create/", create_group, name="create_group"),
    path("group-update/<int:id>/", update_group, name="update_group"),
    path('group-detail/<int:id>/', group_detail, name='group_detail'),
]