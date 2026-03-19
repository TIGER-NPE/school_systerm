from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.StudentListView.as_view(), name='student_list'),
    path('student/<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('student/<int:pk>/card/', views.student_card, name='student_card'),
    path('student/<int:pk>/report/', views.student_report, name='student_report'),
    path('scan/', views.qr_scan, name='qr_scan'),
]
