from django.contrib import admin
from django import forms
from .models import Student, Subject, Teacher, TestMark


class StudentAdminForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make section optional - will be controlled by JavaScript
        self.fields['section'].required = False


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    form = StudentAdminForm
    list_display = ['student_id', 'first_name', 'last_name', 'email', 'level_type', 'level', 'section', 'is_active']
    list_filter = ['level_type', 'level', 'section', 'is_active', 'enrolled_date']
    search_fields = ['first_name', 'last_name', 'student_id', 'email']
    ordering = ['last_name', 'first_name']
    list_per_page = 25
    
    class Media:
        js = ('admin/js/hide_section.js',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


class TeacherAdminForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subjects'].widget.attrs.update({'class': 'select2'})


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    form = TeacherAdminForm
    list_display = ['teacher_id', 'first_name', 'last_name', 'email', 'phone', 'classes', 'is_active']
    list_filter = ['is_active', 'subjects']
    search_fields = ['first_name', 'last_name', 'teacher_id', 'email']
    ordering = ['last_name', 'first_name']
    filter_horizontal = ('subjects',)


@admin.register(TestMark)
class TestMarkAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'teacher', 'test_type', 'marks', 'max_marks', 'test_date']
    list_filter = ['test_type', 'subject', 'test_date']
    search_fields = ['student__first_name', 'student__last_name', 'student__student_id']
    ordering = ['-test_date', 'student']
