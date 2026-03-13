from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from vaccineapp.forms import ComplaintForm, PatientForm, LoginForm
from vaccineapp.models import Complaint, VaccineSchedule, Appointment, Patient


def complaint_form(request):
    form = ComplaintForm()
    u = request.user
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = u
            obj.save()
            messages.info(request, 'Complaint successfully registered')
            return redirect('user_dashboard')
    return render (request, 'user/complaint_form.html', {'form': form})


def user_registration(request):
    user_form = LoginForm()
    patient_form = PatientForm()
    if request.method == 'POST':
        user_form = LoginForm(request.POST)
        patient_form = PatientForm(request.POST)
        if user_form.is_valid() & patient_form.is_valid():
            user = user_form.save(commit=False)
            user.is_user = True
            user.save()
            patient = patient_form.save(commit=False)
            patient.user = user
            patient.save()
            return redirect('home_page')
    return render(request, 'user/user_registration.html', {'user_form': user_form,'patient_form': patient_form})



@login_required(login_url='login_page')
def complaint_view(request):
    data = Complaint.objects.filter(user=request.user)
    return render(request, 'user/complaint_view.html', {'data': data})


def schedule_view_user(request):
    data = VaccineSchedule.objects.all()
    return render(request, 'user/schedule_view_user.html', {'data': data})

def appointment_add(request,id):
    data =VaccineSchedule.objects.get(id=id)
    u = Patient.objects.get(user=request.user)
    appointment = Appointment.objects.filter(user=u, schedule=data)
    if appointment.exists():
        messages.info(request, 'Appointment already exists')
        return redirect('schedule_view_user')
    else:
        if request.method == 'POST':
            obj = Appointment()
            obj.user = u
            obj.schedule = data
            obj.save()
            messages.info(request, 'Appointment successfully added')
            return redirect('schedule_view_user')
    return render(request, 'user/appointment_add.html', {'data': data})

def appointment_view_user(request):
    user1 = Patient.objects.get(user=request.user)
    data = Appointment.objects.filter(user=user1)
    return render(request, 'user/appointment_view.html', {'data': data})


def profile_details(request):
    data = Patient.objects.get(user=request.user)
    if request.method == 'POST':
        up_form = PatientForm(request.POST, request.FILES, instance=data)
        if up_form.is_valid():
            up_form.save()
            messages.info(request, 'Profile details successfully updated')
            return redirect('user_dashboard')
    else:
        up_form = PatientForm(instance=data)
    return render(request, 'user/profile_details.html', {'form': up_form})


def reportcard_form(request,id):
    data = Appointment.objects.get(id=id)
    return render(request, 'user/reportcard_form.html', {'data': data})


def print_report(request, id):
    report = Appointment.objects.get(id=id)
    return render(request, 'user/print_report.html', {'report': report})