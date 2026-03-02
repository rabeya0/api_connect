
from django.contrib import admin
from django.urls import path
from api.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', student_list),
    path('patient_list/', patient_list),
    path('employee_list/', employee_list),
    path('doctor_list/', doctor_list),
    path('teacher_list/', teacher_list),

    path('student_details/<int:pk>/', student_details),
    path('patient_details/<int:pk>/', patient_details),
    path('doctor_details/<int:pk>/', doctor_details),
    path('teacher_details/<int:pk>/', teacher_details),
    path('employee_details/<int:pk>/', employee_details),
]
