from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet

from main.models import Student, Group, Teacher
from .serializers import StudentModelSerializer, GroupModelSerializer, TeacherModelSerializer
from .paginations import SimplePagePagination


class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentModelSerializer
    pagination_class = SimplePagePagination
    


class GroupViewSet(ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupModelSerializer


class TeacherViewSet(ReadOnlyModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherModelSerializer