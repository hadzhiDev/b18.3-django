from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated, IsAuthenticatedOrReadOnly

from .serializers import StudentSerializer
from main.models import Student


@api_view(["GET"])
@permission_classes([])
def students_list(request):
    students = Student.objects.all()
    serializers = StudentSerializer(students, many=True)
    return Response(serializers.data, status=status.HTTP_200_OK)


@api_view(["GET"])
def student_detail(request, pk):
    student = Student.objects.get(pk=pk)
    serializer = StudentSerializer(student)
    return Response(serializer.data, )


@api_view(["POST"])
def student_create(request):
    print(request.data)
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["PUT"])
def student_update(request, pk):
    student = Student.objects.get(pk=pk)
    serializer = StudentSerializer(student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, )
    return Response(serializer.errors)


@api_view(["DELETE"])
def student_delete(request, pk):
    student = Student.objects.get(pk=pk)
    student.delete()
    return Response({"detail": "No content"}, status=status.HTTP_204_NO_CONTENT)