from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns=[
    path('',views.home,name="home"),
    path('services/',views.services,name="services"),
    path('services/<int:service_id>/',views.service_detail,name='service_detail'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('booking/',views.booking,name="booking"),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path(
    'my-appointments/',
    views.my_appointments,
    name='my_appointments'),
    path(
    'cancel-appointment/<int:booking_id>/',
    views.cancel_appointment,
    name='cancel_appointment'),
    path(
    'reschedule-appointment/<int:booking_id>/',
    views.reschedule_appointment,
    name='reschedule_appointment'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)