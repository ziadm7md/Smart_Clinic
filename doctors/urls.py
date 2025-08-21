from django.urls import path
from . import views

urlpatterns = [
     path('profile/', views.doctor_profile, name='doctor_profile'),
     path('schedule/', views.doctor_schedule_view, name='doctor_schedule'),
     path('edit/', views.edit_profile, name='edit_doctor_profile'),
     path('schedule/add/', views.add_schedule_view, name='add_schedule'),
path('schedule/delete/<int:schedule_id>/', views.delete_schedule_view, name='delete_schedule'),

path('profile/', views.edit_profile, name='doctor_profile'),
]
