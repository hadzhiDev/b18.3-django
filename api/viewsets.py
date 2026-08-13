from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly
from rest_framework.filters import OrderingFilter, SearchFilter

from django_filters.rest_framework import DjangoFilterBackend


from main.models import Student, Group, Teacher
from .serializers import StudentModelSerializer, GroupModelSerializer, TeacherModelSerializer
from .paginations import SimplePagePagination
from .permissions import IsSuperUser


class StudentViewSet(ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentModelSerializer
    pagination_class = SimplePagePagination
    permission_classes = (IsAuthenticated,)
    filter_backends = (DjangoFilterBackend, SearchFilter, OrderingFilter)
    filterset_fields = ("age", "group", "group__mentor")
    search_fields = ("first_name", "last_name", "group__name")
    ordering_fields = ("id", "first_name", "last_name", "age")

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update"]:
            return [IsAdminUser()]
        elif self.action == "delete":
            return [IsSuperUser()]
        return super().get_permissions()


class GroupViewSet(ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupModelSerializer
    filterset_fields = ("course", "mentor")


class TeacherViewSet(ReadOnlyModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherModelSerializer