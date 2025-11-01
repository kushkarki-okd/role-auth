from django.shortcuts import render ,redirect
from django.contrib.auth import authenticate,login as auth_login
from .forms import SignupForm,loginForm

def hod_dashboard(request):
    return render(request,'hod/hod_dashboard.html')
def teacher_dashboard(request):
    return render(request , 'teacher/teacher_dashboard.html')
def student_dashboard(request):
    return render(request,'student/student_dashboard.html')

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})
def login(request):
    if request.method=='POST':
        form=loginForm(request, data=request.POST)
        if form.is_valid():
            username=form.cleaned_data.get('username')
            password=form.cleaned_data.get('password')
            user=authenticate(request, username=username , password=password)
            if user is not None:
                auth_login(request,user)
                
                if user.role == 'hod':
                    return redirect('hod_dashboard')
                elif user.role == 'staff':
                    return redirect('staff_dashboard')
                else:
                    return redirect('student_dashboard')
    else:
        form =loginForm()
    return render(request, 'login.html', {'form': form})


