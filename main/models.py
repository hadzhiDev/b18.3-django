from django.db.models import Model
from django.db import models
from django.core.exceptions import ValidationError


class Student(Model):
    avatar = models.ImageField(verbose_name='аватарка', null=True, blank=True)
    first_name = models.CharField(max_length=300, verbose_name="Имя")
    last_name = models.CharField(max_length=200, verbose_name="Фамилия")
    age = models.IntegerField(verbose_name="Возраст", blank=True, null=True)
    phone_number = models.CharField(max_length=20, verbose_name="Номер телефона")
    parent_phone_number = models.CharField(max_length=20, verbose_name="Номер телефона родителя",
                                           blank=True, null=True)
    group = models.ForeignKey("Group", on_delete=models.CASCADE, verbose_name='Группа', null=True, blank=True)

    class Meta:
        verbose_name = "Студент"
        verbose_name_plural = "Студенты"

    def __str__(self):
        return f"{self.first_name} - {self.last_name}"


class StudentMark(Model):
    mark = models.PositiveIntegerField(verbose_name="Оценка")
    student = models.ForeignKey(Student, on_delete=models.CASCADE, verbose_name='Студент',
                                related_name="marks")

    class Meta:
        verbose_name = "Оценка студента"
        verbose_name_plural = "Оценки студентов"

    def __str__(self):
        return f"{self.student.first_name} - {self.mark}"


class Group(Model):
    name = models.CharField(max_length=100, verbose_name='Название', unique=True)
    start_date = models.DateField(verbose_name='Дата начала')   
    end_date = models.DateField(verbose_name='Дата окончания', blank=True, null=True)
    course = models.CharField(max_length=100, verbose_name='Название курса')
    students_count = models.IntegerField(verbose_name='Количество студентов')
    contract = models.FloatField(verbose_name='Сумма контракта', default=8000)
    mentor = models.ForeignKey("Teacher", on_delete=models.SET_NULL, verbose_name="Ментор",
                               null=True, blank=True, related_name="groups")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.name

    class Meta: 
        verbose_name = "Группа"
        verbose_name_plural = "Группы"


class Teacher(Model):
    DIRECTION_CHOISES = (
        ("be", "Back-End"),
        ("fe", "Front-End"),
        ("smm", "SMM")
    )
    first_name = models.CharField(verbose_name='Имя', max_length=250)
    direction = models.CharField(max_length=100, verbose_name="направление", 
                                 choices=DIRECTION_CHOISES)
    
    class Meta:
        verbose_name = "Учитель"
        verbose_name_plural = "Учителя"
    
    def __str__(self):
        return self.first_name
    
    