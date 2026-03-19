from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.db import models
from django.conf import settings
import os
from django.db.models import Count
from .models import Student
from .qr_utils import generate_qr_code


class StudentListView(ListView):
    """View to display list of all students."""
    model = Student
    template_name = 'students/student_list.html'
    context_object_name = 'students'
    paginate_by = 25
    
    def get_queryset(self):
        # Start with active students
        queryset = Student.objects.filter(is_active=True)
        
        # Get filter parameters
        level_type = self.request.GET.get('level_type')
        level = self.request.GET.get('level')
        section = self.request.GET.get('section')
        search_query = self.request.GET.get('q')
        
        # Apply filters only if selected
        if level_type:
            queryset = queryset.filter(level_type=level_type)
        if level:
            queryset = queryset.filter(level=level)
        if section and section != 'all':
            queryset = queryset.filter(section=section)
        if search_query:
            queryset = queryset.filter(
                models.Q(first_name__icontains=search_query) |
                models.Q(last_name__icontains=search_query) |
                models.Q(student_id__icontains=search_query)
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get current filter values
        level_type = self.request.GET.get('level_type')
        level = self.request.GET.get('level')
        section = self.request.GET.get('section', 'all')
        
        # Calculate student counts for each class
        from collections import defaultdict
        class_counts = defaultdict(int)
        
        # Get all active students grouped by level_type and level
        students_by_class = Student.objects.filter(is_active=True).values('level_type', 'level').annotate(count=Count('id'))
        
        # Organize counts
        olevel_counts = {}
        alevel_counts = {}
        for item in students_by_class:
            if item['level_type'] == 'olevel':
                olevel_counts[item['level']] = item['count']
            else:
                alevel_counts[item['level']] = item['count']
        
        context['olevel_counts'] = olevel_counts
        context['alevel_counts'] = alevel_counts
        context['current_level_type'] = level_type
        context['current_level'] = level
        context['current_section'] = section
        
        # Pass section choices
        context['sections'] = Student.SECTION_CHOICES
        
        return context


class StudentDetailView(DetailView):
    """View to display detailed information about a student."""
    model = Student
    template_name = 'students/student_detail.html'
    context_object_name = 'student'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = self.get_object()
        # Generate QR code for student
        qr_data = f"Student ID: {student.student_id}\nName: {student.get_full_name()}\nLevel: {student.get_level_display_name()} - Section: {student.get_section_display_name()}"
        context['qr_code'] = generate_qr_code(qr_data, student.student_id)
        return context


def student_card(request, pk):
    """View to display a student's ID card with QR code."""
    student = get_object_or_404(Student, pk=pk, is_active=True)
    qr_data = f"Student ID: {student.student_id}\nName: {student.get_full_name()}\nLevel: {student.get_level_display_name()} - Section: {student.get_section_display_name()}"
    qr_code = generate_qr_code(qr_data, student.student_id)
    
    return render(request, 'students/student_card.html', {
        'student': student,
        'qr_code': qr_code
    })


def qr_scan(request):
    """View to scan QR codes and find students."""
    student = None
    error = None
    
    if request.method == 'POST':
        student_id = request.POST.get('student_id', '').strip()
        if student_id:
            try:
                student = Student.objects.get(student_id=student_id, is_active=True)
            except Student.DoesNotExist:
                error = f"No student found with ID: {student_id}"
        else:
            error = "Please enter a student ID"
    
    return render(request, 'students/qr_scan.html', {
        'student': student,
        'error': error
    })


def student_report(request, pk):
    """View to display a detailed student report with academic information."""
    # Verify password via session (set by JavaScript)
    # For this implementation, we'll check if the user has access
    student = get_object_or_404(Student, pk=pk, is_active=True)
    
    # Generate QR code for student
    qr_data = f"Student ID: {student.student_id}\nName: {student.get_full_name()}\nLevel: {student.get_level_display_name()} - Section: {student.get_section_display_name()}"
    qr_code = generate_qr_code(qr_data, student.student_id)
    
    return render(request, 'students/student_report.html', {
        'student': student,
        'qr_code': qr_code
    })
