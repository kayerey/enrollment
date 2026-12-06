from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'last_name', 'first_name', 'course', 'section', 'status')
    list_filter = ('status', 'year_level', 'section')
    search_fields = ('student_id', 'first_name', 'last_name')

    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'birthdate', 'gender',
                       'civil_status', 'nationality', 'religion'),
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'address'),
        }),
        ('Background Information', {
            'fields': ('father_name', 'father_occupation', 'mother_name',
                       'mother_occupation', 'guardian_contact',
                       'elementary', 'high_school'),
        }),
        ('Enrollment Information', {
            'fields': ('student_id', 'status', 'course', 'year_level',
                       'section', 'date_enrolled'),
        }),
    )