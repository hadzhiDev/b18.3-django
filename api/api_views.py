from rest_framework.decorators import api_view
from rest_framework.response import Response

from .serializers import StudentSerializer
from main.models import Student


@api_view(["GET"])
def students_list(request):
    students = Student.objects.all()
    serializers = StudentSerializer(students, many=True)
    return Response(serializers.data)


@api_view(["GET"])
def student_detail(request, pk):
    student = Student.objects.get(pk=pk)
    serializer = StudentSerializer(student)
    return Response(serializer.data)


@api_view(["POST"])
def student_create(request):
    print(request.data)
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(["PUT"])
def student_update(request, pk):
    student = Student.objects.get(pk=pk)
    serializer = StudentSerializer(student, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(["DELETE"])
def student_delete(request, pk):
    student = Student.objects.get(pk=pk)
    student.delete()
    return Response({"detail": "No content"})