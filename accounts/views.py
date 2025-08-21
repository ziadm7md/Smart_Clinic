from django.shortcuts import render, redirect
from .forms import PatientSignUpForm, DoctorSignUpForm
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from doctors.models import Doctor
from patients.models import Patient

def custom_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # التوجيه حسب نوع المستخدم
            if hasattr(user, 'doctor'):
                return redirect('/doctors/profile/')
            elif hasattr(user, 'patient'):
                return redirect('/patients/profile/')
            else:
                return redirect('/')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})
def home(request):
    return render(request, 'home.html')

def signup_choice(request):
    return render(request, 'accounts/signup_choice.html')

def signup_patient(request):
    if request.method == 'POST':
        form = PatientSignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  
    else:
        form = PatientSignUpForm()
    return render(request, 'accounts/signup_patient.html', {'form': form})

def signup_doctor(request):
    if request.method == 'POST':
        form = DoctorSignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    else:
        form = DoctorSignUpForm()
    return render(request, 'accounts/signup_doctor.html', {'form': form})

