from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm

def custom_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # التوجيه حسب نوع المستخدم
            if hasattr(user, 'doctor'):
                return redirect('doctor_profile')
            elif hasattr(user, 'patient'):
                return redirect('patient_profile')
            else:
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})