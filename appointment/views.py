from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from .models import Appointment
from .forms import AppointmentForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from .forms import CustomLoginForm
from datetime import datetime, date
from django.utils.dateparse import parse_date
from django.shortcuts import get_object_or_404
from datetime import time, timedelta
from django.contrib.messages import get_messages
from django.contrib.messages.storage.base import BaseStorage
from django.contrib.messages import constants as message_constants

def home(request):
    if request.user.is_authenticated:
        logout(request)  
    return render(request, 'appointment/home_page.html')

def admin_check(user):
    return user.is_authenticated and user.is_staff

def user_check(user):
    return user.is_authenticated and not user.is_staff

# Admin Login
def admin_login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_staff:
                login(request, user)
                return redirect('dashboard_admin')
            else:
                messages.error(request, 'You are not authorized as admin.')
    else:
        form = AuthenticationForm()
    return render(request, 'appointment/login_admin.html', {'form': form})
def user_login_view(request):
    if '_messages' in request.session:
        del request.session['_messages']
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if not user.is_staff:
                login(request, user)
                return redirect('dashboard_user')
            else:
                messages.error(request, 'Admins must use the admin login.')
    else:
        form = AuthenticationForm()

    return render(request, 'appointment/login_user.html', {'form': form})



def is_admin(user):
    return user.is_authenticated and user.is_staff

@login_required
@user_passes_test(lambda u: not u.is_staff)
def user_dashboard_view(request):
    return render(request, 'appointment/dashboard_user.html')

@login_required
@user_passes_test(is_admin)
def admin_dashboard_view(request):
    return render(request, 'appointment/dashboard_admin.html')


@login_required(login_url='user_login')
def my_appointments(request):
    appointments = Appointment.objects.filter(user=request.user)
    return render(request, 'appointment/view_my_appointments.html', {'appointments': appointments})


@login_required(login_url='user_login')
def create_appointment(request):
    available_slots = generate_time_slots()
    today = date.today().strftime("%Y-%m-%d")  

    if request.method == 'POST':
        selected_date = request.POST.get('date')
        selected_time = request.POST.get('time')
        selected_time_obj = datetime.strptime(selected_time, "%H:%M").time()

        storage = get_messages(request)
        for _ in storage:
            pass

        if selected_date < today:
            messages.error(request, "Invalid Date.")
        else:
            existing = Appointment.objects.filter(
                date=selected_date,
                time=selected_time_obj
            ).exclude(status='cancelled').exists()

            if existing:
                messages.error(request, "This time slot is already booked")
            else:
                Appointment.objects.create(
                    user=request.user,
                    name=request.POST.get('name'),
                    age=int(request.POST.get('age')),
                    date=selected_date,
                    time=selected_time_obj,
                    description=request.POST.get('description')
                )
                messages.success(request, "Appointment booked successfully!")
                return redirect('view_my_appointments')

    return render(request, 'appointment/book_appointment.html', {
        'available_slots': available_slots,
        'today': today
    })


def user_register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login_user') 
    else:
        form = UserCreationForm()
    return render(request, 'appointment/register_user.html', {'form': form})



def logout_view(request):
    logout(request)
    return redirect('home_page')


class CustomLoginView(LoginView):
    template_name = 'login.html' 
    authentication_form = CustomLoginForm


def view_all_appointments(request):
    appointments = Appointment.objects.all()
    context = {
        'appointments': appointments
    }
    return render(request, 'view_all_appointments.html', context)


def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    if appointment.status == 'cancelled':
        if request.user.is_staff:
            messages.warning(request, f"Appointment ID {appointment_id} is already cancelled.")
    else:
        appointment.status = 'cancelled'
        appointment.save()

    return redirect('view_all_appointments')


def view_user_appointments(request):
    if request.user.is_authenticated:
        appointments = Appointment.objects.filter(user=request.user).order_by('-date')
        return render(request, 'view_my_appointments.html', {'appointments': appointments})
    return redirect('login_user')


def generate_time_slots():
    start = datetime.strptime('10:00 AM', '%I:%M %p').time()
    end = datetime.strptime('6:00 PM', '%I:%M %p').time()

    slots = []
    current = datetime.combine(datetime.today(), start)

    while current.time() < end:
        slots.append(current.time())
        current += timedelta(minutes=30)
    return slots
