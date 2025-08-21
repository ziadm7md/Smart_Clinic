from django.shortcuts import render, redirect
from .forms import PatientProfileForm as PatientForm
from .models import Patient
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

@login_required
def patient_profile(request):
    try:
        patient_obj = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        return HttpResponseForbidden("You are not authorized to view this page.")
    return render(request, 'patients/profile.html', {'patient': patient_obj})

@login_required
def edit_profile(request):
    patient_obj = Patient.objects.get(user=request.user)
    if request.method == 'POST':
        form = PatientForm(request.POST, instance=patient_obj)
        if form.is_valid():
            form.save()
            return redirect('patient_profile')
    else:
        form = PatientForm(instance=patient_obj)

    return render(request, 'patients/edit_profile.html', {'form': form})

def confirm_appointment(request):
    return render(request, 'appointment/confirm.html')
