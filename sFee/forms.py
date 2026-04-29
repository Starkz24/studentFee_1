from django import forms

from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            'usn',
            'name',
            'semester',
            'exam_fee',
            'exam_fee_paid'
        ]