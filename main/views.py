from django.shortcuts import render, redirect

from main.forms import StudentForm
from main.models import Student, Group, Teacher, StudentMark

# Create your views here.


def main(request):
    students_list = Student.objects.all()
    groups_list = Group.objects.all()
    return render(request, 'index.html', {
        "students_list": students_list,
        "groups_list": groups_list,
    })


def about(request):
    return render(request, "about.html")


def student_detail(request, id):
    student = Student.objects.get(id=id)
    return render(request, "crud/student_detail.html", {
        "student": student
    })


def create_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = StudentForm()
    return render(request, 'crud/create_student.html', {'form': form})


# def create_student(request):
#     if request.method == 'POST':
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         age = request.POST.get('age')
#         phone_number = request.POST.get('phone_number')
#         parent_phone_number = request.POST.get('parent_phone_number')
#         group_id = request.POST.get('group')
#         avatar = request.FILES.get('avatar')

#         Student.objects.create(
#             first_name=first_name,
#             last_name=last_name,
#             age=age,
#             phone_number=phone_number,
#             parent_phone_number=parent_phone_number,
#             group_id=group_id,
#             avatar=avatar
#         )
#         return redirect('main')

#     groups = Group.objects.all()
#     return render(request, 'crud/create_student.html', {'groups': groups})


def update_student(request, id):
    student = Student.objects.get(id=id)
    groups = Group.objects.all()

    if request.method == 'POST':
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.age = request.POST.get('age')
        student.phone_number = request.POST.get('phone_number')
        student.parent_phone_number = request.POST.get('parent_phone_number')
        student.group_id = request.POST.get('group')

        if request.FILES.get('avatar'):
            student.avatar = request.FILES.get('avatar')

        student.save()
        return redirect('main')

    return render(request, 'crud/update_student.html', {'student': student, 'groups': groups})


 
def group_detail(request, id):
    group = Group.objects.get(id=id)
    return render(request, "group_detail.html", {
        "group": group
    })


def create_group(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        course = request.POST.get('course')
        students_count = request.POST.get('students_count')
        contract = request.POST.get('contract')
        mentor_id = request.POST.get('mentor_id')
        created_at = request.POST.get('created_at')

        Group.objects.create(
            name=name,
            start_date=start_date,
            end_date=end_date,
            course=course,
            students_count=students_count,
            contract=contract,
            mentor_id=mentor_id,
            created_at=created_at
        )
        return redirect('main')

    teachers = Teacher.objects.all()
    return render(request, 'create_student.html', {'teachers': teachers})


def update_group(request, id):
    group = Group.objects.get(id=id)
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        group.name = request.POST.get('name')
        group.start_date = request.POST.get('start_date')
        group.end_date = request.POST.get('end_date')
        group.course = request.POST.get('course')
        group.students_count = request.POST.get('students_count')
        group.contract = request.POST.get("contract")
        group.mentor_id = request.POST.get('mentor_id')
        group.created_at = request.POST.get('created_at')

        group.save()
        return redirect('main')

    return render(request, 'update_student.html', {'group': group, 'teachers': teachers})