from django.urls import path
from . import views
urlpatterns = [
    path('',views.signup, name='signup'),
    path('login/',views.login ,name='login'),
    path('student_dashboard/',views.student_dashboard, name='student_dashboard'),
    path('teacher_dashboard/',views.teacher_dashboard,name='teacher_dashboard'),
    path('hod_dashboard/',views.hod_dashboard,name='hod_dashboard'),
]