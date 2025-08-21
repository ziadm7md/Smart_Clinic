from django.contrib import admin
from .models import Patient
@admin.register(Patient)
class patientAdmin(admin.ModelAdmin):
    list_display = ('user','age','gender','phone')



