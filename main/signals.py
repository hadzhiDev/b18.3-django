import os

from django.conf import settings
from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete, pre_delete

from main.models import Student


@receiver(pre_delete, sender=Student)
def delete_student_avatar(sender, instance: Student, **kwargs):
    if instance.avatar:
        print(f'{settings.BASE_DIR}{instance.avatar.url}')
        os.remove(f'{settings.BASE_DIR}{instance.avatar.url}')
    

@receiver(post_save, sender=Student)
def increes_group_students_counts(sender, instance: Student, **kwargs):
    if instance.group:
        instance.group.students_count += 1
        instance.group.save()