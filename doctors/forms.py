from django import forms
from django.contrib.auth.models import User
from .models import Doctor
from .models import DoctorSchedule

class DoctorProfileForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    first_name = forms.CharField(max_length=30)
    last_name = forms.CharField(max_length=30)
    email = forms.EmailField()
    specialization = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)
    gender = forms.ChoiceField(choices=Doctor.GENDER_CHOICES)
    schedule = forms.CharField(widget=forms.Textarea)

    class Meta:
        model = User
        fields = ['username', 'password', 'first_name', 'last_name', 'email','specialization']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
            Doctor.objects.create(
                user=user,
                first_name=self.cleaned_data['first_name'],
                last_name=self.cleaned_data['last_name'],
                phone=self.cleaned_data['phone'],
                gender=self.cleaned_data['gender'],
                email=self.cleaned_data['email'],
                specialization=self.cleaned_data['specialization']
            )
        return user

class DoctorEditProfileForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = Doctor
        fields = ['first_name', 'last_name', 'email', 'specialization', 'phone', 'gender', 'schedule']

    def save(self, commit=True):
        doctor = super().save(commit=False)
        if commit:
            doctor.save()
            doctor.user.email = self.cleaned_data['email']
            doctor.user.save()
        return doctor

class ScheduleForm(forms.ModelForm):
     class Meta:
        model = DoctorSchedule
        fields = ['day', 'start_time', 'end_time'] 
        widgets = {
            'day': forms.Select(attrs={'class': 'form-control'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
        }
