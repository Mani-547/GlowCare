from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail

from .models import Service,Booking
from .forms import BookingForm,RescheduleForm

def home(request):
    return render(request,"booking/home.html")

def services(request):
    
    services=Service.objects.all()
    return render(request, 'booking/services.html',{'services':services})

def service_detail(request,service_id):
    
    service=Service.objects.get(id=service_id)
    return render(request, 'booking/service_detail.html',{'service':service})

def about(request):

    return render(request, 'booking/about.html')

def contact(request):

    return render(request, 'booking/contact.html')


@login_required
def booking(request):

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)

            booking.user = request.user

            booking.save()
            send_mail(
            subject='GlowCare Appointment Confirmation',
            message=f"""
            Hello {booking.name},

            Your GlowCare appointment has been booked successfully.

            Service: {booking.service.name}
            Date: {booking.date}
            Time: {booking.time}
            Phone: {booking.phone}

            Thank you for choosing GlowCare!

            GlowCare Team
            """,
               from_email='glowcare@example.com',
               recipient_list=[request.user.email],
            )

            messages.success(
        request,
        'Your appointment has been booked successfully!'
    )

            return render(
                request,
                'booking/booking.html',
                {'form': BookingForm()}
            )

    else:

        form = BookingForm()

        service_id = request.GET.get('service')

        if service_id:

            form.fields['service'].initial = service_id

    return render(
        request,
        'booking/booking.html',
        {'form': form}
    )


def register(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        if not username or not email or not password:

            messages.error(
                request,
                'Please fill in all fields.'
            )

            return render(
                request,
                'booking/register.html'
            )

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                'Username already exists. Please choose another username.'
            )

            return render(
                request,
                'booking/register.html',
                {

                         'username': username,
                         'email': email,
                }
            )

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(
            request,
            'Registration successful! You can now login.'
        )

        return redirect('login')

    return render(request, 'booking/register.html')

def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                'Login successful!'
            )

            return redirect('home')

        else:

            messages.error(
                request,
                'Invalid username or password.'
            )

    return render(request, 'booking/login.html')


def logout_user(request):
    logout(request)
    return redirect('home')

@login_required
def my_appointments(request):

    appointments = Booking.objects.filter(
        user=request.user
    ).order_by('-date', '-time')

    return render(
        request,
        'booking/my_appointments.html',
        {'appointments': appointments}
    )


@login_required
def cancel_appointment(request, booking_id):

    appointment = Booking.objects.get(
        id=booking_id,
        user=request.user
    )

    if request.method == 'POST':

        appointment.delete()

        messages.success(
            request,
            'Your appointment has been cancelled successfully.'
        )

        return redirect('my_appointments')

    return redirect('my_appointments')


@login_required
def reschedule_appointment(request, booking_id):

    appointment = Booking.objects.get(
        id=booking_id,
        user=request.user
    )

    if request.method == 'POST':

        form = RescheduleForm(
            request.POST,
            instance=appointment
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Your appointment has been rescheduled successfully.'
            )

            return redirect('my_appointments')

    else:

        form = RescheduleForm(
            instance=appointment
        )

    return render(
        request,
        'booking/reschedule.html',
        {
            'form': form,
            'appointment': appointment
        }
    )