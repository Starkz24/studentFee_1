from django.contrib import admin

from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'usn',
        'name',
        'semester',
        'exam_fee',
        'exam_fee_paid'
    )

    search_fields = (
        'usn',
        'name'
    )

    list_filter = (
        'semester',
        'exam_fee_paid'
    )