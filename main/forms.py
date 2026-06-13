from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            'avatar',
            'first_name',
            'last_name',
            'age',
            'phone_number',
            'parent_phone_number',
            'group',
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Введите имя',
                'class': 'input_class'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Введите фамилию',
                'class': 'input_class'
            }),
            'age': forms.NumberInput(attrs={
                'placeholder': 'Введите возраст',
                'class': 'input_class'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': '+996 XXX XXX XXX',
                'class': 'input_class'
            }),
            'parent_phone_number': forms.TextInput(attrs={
                'placeholder': '+996 XXX XXX XXX',
                'class': 'input_class'
            }),
        }