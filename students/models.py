from django.db import models
from django.utils import timezone


class Student(models.Model):
    """Model representing a student in the school system."""
    
    # Level choices - Senior 1-3 for O-Level, L3-L5 for A-Level
    LEVEL_CHOICES = [
        ('1', 'Senior 1'),
        ('2', 'Senior 2'),
        ('3', 'Senior 3'),
        ('4', 'L3'),
        ('5', 'L4'),
        ('6', 'L5'),
    ]
    
    # Level type: O-Level or A-Level
    LEVEL_TYPE_CHOICES = [
        ('olevel', 'O-Level'),
        ('alevel', 'A-Level'),
    ]
    
    # Section choices based on level type
    SECTION_CHOICES = [
        # O-Level sections
        ('software_development', 'Software Development'),
        ('multimedia', 'Multimedia'),
        ('building_construction', 'Building Construction'),
        ('tourism', 'Tourism'),
        ('electronic', 'Electronic'),
        # A-Level sections
        ('accounting', 'Accounting'),
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)
    photo = models.ImageField(upload_to='students/', blank=True, null=True)
    level_type = models.CharField(max_length=20, choices=LEVEL_TYPE_CHOICES, verbose_name='Level Type')
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, verbose_name='Class', help_text='Senior 1-3 for O-Level, Senior 4-6 for A-Level')
    section = models.CharField(max_length=30, choices=SECTION_CHOICES, verbose_name='Section/Stream', blank=True, null=True)
    enrolled_date = models.DateField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_level_display_name(self):
        """Get the appropriate level display based on level type."""
        if self.level_type == 'alevel':
            # A-Level: L3, L4, L5
            alevel_map = {'4': 'L3', '5': 'L4', '6': 'L5'}
            return alevel_map.get(self.level, self.level)
        else:
            # O-Level: Senior 1-3
            return self.get_level_display()
    
    def get_section_display_name(self):
        """Get the display name for the section."""
        for code, name in self.SECTION_CHOICES:
            if code == self.section:
                return name
        return self.section


class Subject(models.Model):
    """Model representing a subject in the school system."""
    
    SUBJECT_CHOICES = [
        # O-Level subjects
        ('mathematics', 'Mathematics'),
        ('english', 'English'),
        ('physics', 'Physics'),
        ('chemistry', 'Chemistry'),
        ('biology', 'Biology'),
        ('history', 'History'),
        ('geography', 'Geography'),
        ('computer_studies', 'Computer Studies'),
        ('commerce', 'Commerce'),
        ('accounting', 'Accounting'),
        # Technical subjects
        ('software_development', 'Software Development'),
        ('multimedia', 'Multimedia'),
        ('building_construction', 'Building Construction'),
        ('tourism', 'Tourism'),
        ('electronic', 'Electronic'),
        # A-Level subjects
        ('advanced_mathematics', 'Advanced Mathematics'),
        ('advanced_physics', 'Advanced Physics'),
        ('advanced_chemistry', 'Advanced Chemistry'),
        ('advanced_biology', 'Advanced Biology'),
        ('business_studies', 'Business Studies'),
        ('economics', 'Economics'),
        ('principles_of_accounting', 'Principles of Accounting'),
    ]
    
    name = models.CharField(max_length=50, choices=SUBJECT_CHOICES, unique=True)
    
    def __str__(self):
        return self.get_name_display()


class Teacher(models.Model):
    """Model representing a teacher in the school system."""
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    teacher_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='teachers/', blank=True, null=True)
    subjects = models.ManyToManyField(Subject, related_name='teachers', blank=True, verbose_name='Subjects to Teach')
    # Classes the teacher can teach (stored as comma-separated values)
    classes = models.CharField(max_length=100, blank=True, verbose_name='Classes to Teach (e.g., 1,2,3 for Senior 1-3 or 4,5,6 for L3-L5)')
    is_active = models.BooleanField(default=True)
    created_date = models.DateField(default=timezone.now)
    
    class Meta:
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.teacher_id})"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_classes_list(self):
        """Return list of class values."""
        if self.classes:
            return self.classes.split(',')
        return []
    
    def get_classes_display_names(self):
        """Return human-readable class names."""
        class_map = {
            '1': 'Senior 1', '2': 'Senior 2', '3': 'Senior 3',
            '4': 'L3', '5': 'L4', '6': 'L5'
        }
        classes = self.get_classes_list()
        return [class_map.get(c, c) for c in classes]


class TestMark(models.Model):
    """Model representing test marks assigned by teachers."""
    
    TEST_TYPES = [
        ('class_test', 'Class Test'),
        ('mid_term', 'Mid Term'),
        ('end_term', 'End Term'),
        ('assignment', 'Assignment'),
        ('project', 'Project'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='test_marks')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='test_marks')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='test_marks')
    test_type = models.CharField(max_length=20, choices=TEST_TYPES)
    marks = models.DecimalField(max_digits=5, decimal_places=2)
    max_marks = models.DecimalField(max_digits=5, decimal_places=2, default=100)
    test_date = models.DateField(default=timezone.now)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-test_date', 'subject']
    
    def __str__(self):
        return f"{self.student.get_full_name()} - {self.subject.get_name_display()} - {self.get_test_type_display()} ({self.marks}/{self.max_marks})"
    
    def get_percentage(self):
        if self.max_marks > 0:
            return (self.marks / self.max_marks) * 100
        return 0
