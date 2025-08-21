from django.http import HttpResponseForbidden
from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ScheduleForm
from .models import Doctor, DoctorSchedule
from .forms import DoctorProfileForm



@login_required
@login_required
def doctor_profile(request):
    try:
        doctor = Doctor.objects.get(user=request.user)
    except Doctor.DoesNotExist:
        return HttpResponseForbidden("You are not authorized to view this page.")
    context = {
        'username': doctor.user.get_username(),
        'email': doctor.user.email,
        'specialization': doctor.specialization,
    }
    return render(request, 'doctors/profile.html', context)


@login_required
def doctor_schedule_view(request):
    doctor = get_object_or_404(Doctor, user=request.user)
    schedule = DoctorSchedule.objects.filter(doctor=doctor)
    return render(request, 'doctors/schedule.html', {'schedule': schedule})

@login_required
def add_schedule_view(request):
    doctor = get_object_or_404(Doctor, user=request.user)
    if request.method == 'POST':
        form = ScheduleForm(request.POST)
        if form.is_valid():
            schedule = form.save(commit=False)
            schedule.doctor = doctor
            schedule.save()
            return redirect('doctor_schedule')
    else:
        form = ScheduleForm()
    return render(request, 'doctors/schedule.html', {'form': form})

@login_required
def delete_schedule_view(request, schedule_id):
    schedule = get_object_or_404(DoctorSchedule, id=schedule_id)
    if schedule.doctor.user == request.user:
        schedule.delete()
    return redirect('doctor_schedule')

@login_required
def edit_profile(request):
    doctor = get_object_or_404(Doctor, user=request.user)

    if request.method == 'POST':
        form = DoctorProfileForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            return redirect('edit_profile')
    else:
        form = DoctorProfileForm(instance=doctor, initial={'email': request.user.email})

    return render(request, 'doctors/profile.html', {
        'form': form,
        'doctor': doctor
    })
