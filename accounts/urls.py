from django.urls import path
from . import views

urlpatterns = [
     path('signup/', views.signup_choice, name='signup_choice'),
     path('signup/patient/', views.signup_patient, name='signup_patient'),
     path('signup/doctor/', views.signup_doctor, name='signup_doctor'),

]

