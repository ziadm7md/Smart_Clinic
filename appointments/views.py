from django.shortcuts import render
from django.shortcuts import render, redirect
from .forms import AppointmentForm
from django.contrib.auth.models import User

def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        form.fields['doctor'].queryset = User.objects.filter(groups__name='Doctor')

        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user  
            appointment.save()
            return redirect('appointment_success')  
    else:
        form = AppointmentForm()
        form.fields['doctor'].queryset = User.objects.filter(groups__name='Doctor')
    return render(request, 'appointments/book.html', {'form': form})

def browse_doctors(request):
    doctors = User.objects.filter(groups__name='Doctor')  
    return render(request, 'appointments/browse_doctors.html', {'doctors': doctors})

def appointment_success(request):
    return render(request, 'appointments/confirm.html')

def confirm_appointment(request):
    return render(request, 'appointment/confirm.html')

def appointments_home(request):
    return render(request, 'appointments/book.html')