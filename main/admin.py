from django.contrib import admin
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _

from .models import Student, Group, StudentMark, Teacher

# Register your models here.


class StudentMarkInline(admin.TabularInline):
    model = StudentMark
    extra = 1


class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "id", "first_name", "last_name", "phone_number", 
        "group", "get_avatar"
    )
    list_display_links = ("id", "first_name")
    search_fields = ("first_name", "last_name", "phone_number")
    list_filter = ("group",)
    # exclude = ("age", "parent_phone_number")
    # fields = ("first_name", "last_name", "age", "phone_number", "group")
    inlines = (StudentMarkInline,)
    # list_per_page = 2

    @admin.display(description=_('Аватарка'))
    def get_avatar(self, student):
        if student.avatar:
            return mark_safe(
                f'<img src="{student.avatar.url}" alt="{student.first_name}" width="100px" />'
            )
        return '-'


class GroupAdmin(admin.ModelAdmin):
    list_display = ("name", "course", "start_date", "students_count", "mentor")
    search_fields = ("name", "course", "mentor__first_name")
    list_filter = ("mentor",)
    readonly_fields = ("created_at",)


class StudentMarkAdmin(admin.ModelAdmin):
    list_display = ("student__first_name", "mark")
    list_display_links = ("student__first_name",)
    search_fields = ("student__first_name",)
    list_filter = ("student__first_name",)

    # def has_change_permission(self, request, obj = ...):
    #     return False
    
    # def has_add_permission(self, request):
    #     return False

    # def has_delete_permission(self, request, obj = ...):
    #     return False

    # def has_view_permission(self, request, obj = ...):
    #     return False


admin.site.register(Student, StudentAdmin)
admin.site.register(Group, GroupAdmin)
admin.site.register(StudentMark, StudentMarkAdmin)
# admin.site.register(Teacher, TeacherAdmin)