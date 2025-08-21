from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_appointment, name='book_appointment'),
    path('doctors/', views.browse_doctors, name='browse_doctors'),
    path('success/', views.appointment_success, name='appointment_success'),
    path('confirm/', views.confirm_appointment, name='confirm_appointment'),
    path('', views.appointments_home, name='appointments_home'),
]


