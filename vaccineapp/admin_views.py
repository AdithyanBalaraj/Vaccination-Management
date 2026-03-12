from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from vaccineapp.filters import UserFilter, NurseFilter, VaccineFilter, HospitalFilter
from vaccineapp.forms import HospitalForm, LoginForm, NurseForm, PatientForm, VaccineForm, ScheduleAdd
from vaccineapp.models import Patient, Nurse, Hospital, Vaccine, Complaint, VaccineSchedule, Appointment


def hospital_form(request):
    form = HospitalForm()
    if request.method == 'POST':
        form = HospitalForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home_page')
    return render(request, 'admin/hospital.html', {'form': form})

def nurse_form(request):
    user_form = LoginForm()
    nurse_form = NurseForm()
    if request.method == 'POST':
        user_form = LoginForm(request.POST)
        nurse_form = NurseForm(request.POST)
        if user_form.is_valid() & nurse_form.is_valid():
            user = user_form.save(commit=False)
            user.is_nurse = True
            user.save()
            nurse = nurse_form.save(commit=False)
            nurse.user = user
            nurse.save()
            return redirect('home_page')
    return render(request, 'nurse/nurse.html', {'user_form': user_form,'nurse_form': nurse_form})

def patient_form(request):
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
    return render(request, 'user/user.html', {'user_form': user_form,'patient_form': patient_form})

def vaccine_form(request):
    form = VaccineForm()
    if request.method == 'POST':
        form = VaccineForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    return render(request, 'admin/vaccine.html', {'form': form})

def user_update(request,id):
    data = Patient.objects.get(id=id)
    if request.method == 'POST':
        up_form = PatientForm(request.POST, request.FILES,instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('user_view')
    else:
        up_form = PatientForm(instance=data)
    return render(request, 'user/user_update.html', {'up_form': up_form})


def user_delete(request, id):
        data = Patient.objects.get(id=id)
        data.delete()
        return redirect('user_view')
def nurse_delete(request, id):
    data = Nurse.objects.get(id=id)
    data.delete()
    return redirect('nurse_view')

def hospital_delete(request, id):
    data = Hospital.objects.get(id=id)
    data.delete()
    return redirect('hospital_view')
def vaccine_delete(request, id):
    data = Vaccine.objects.get(id=id)
    data.delete()
    return redirect('vaccine_view')

def nurse_update(request, id):
    data = Nurse.objects.get(id=id)
    if request.method == 'POST':
        up_form = NurseForm(request.POST, request.FILES,instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('nurse_view')
    else:
        up_form = NurseForm(instance=data)
    return render(request, 'nurse/nurse_update.html', {'up_form': up_form})

def hospital_update(request, id):
    data = Hospital.objects.get(id=id)
    if request.method == 'POST':
        up_form = HospitalForm(request.POST, request.FILES,instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('hospital_view')
    else:
        up_form = HospitalForm(instance=data)
    return render(request, 'admin/hospital_update.html', {'up_form': up_form})

def vaccine_update(request, id):
    data = Vaccine.objects.get(id=id)
    if request.method == 'POST':
        up_form = VaccineForm(request.POST, request.FILES,instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('vaccine_view')
    else:
        up_form = VaccineForm(instance=data)
    return render(request, 'admin/vaccine_update.html', {'up_form': up_form})


@login_required(login_url='login_page')
def complaint_view(request):
    data = Complaint.objects.all()
    return render(request, 'admin/complaint_view_admin.html', {'data': data})


def complaint_reply(request,id):
    data = Complaint.objects.get(id=id)
    if request.method == 'POST':
        reply = request.POST.get('reply')
        data.reply = reply
        data.save()
        messages.info(request, 'Complaint Reply Successfully Updated')
        return redirect('complaint_view_admin')
    return render(request, 'admin/complaint_reply.html', {'data': data})

def schedule_view_admin(request):
    data = VaccineSchedule.objects.all()
    return render(request, 'admin/schedule_view_admin.html', {'data': data})

def schedule_update_admin(request,id):
    data = VaccineSchedule.objects.get(id=id)
    if request.method == 'POST':
        up_form = ScheduleAdd(request.POST, instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('schedule_view_admin')
    else:
        up_form = ScheduleAdd(instance=data)
    return render(request, 'admin/schedule_update_admin.html', {'up_form': up_form})


def schedule_delete_admin(request, id):
    data = VaccineSchedule.objects.get(id=id)
    return render(request,'admin/schedule_delete_admin.html', {'data': data})


def schedule_delete_admin_data(request, id):
    data = VaccineSchedule.objects.get(id=id)
    data.delete()
    return redirect('schedule_view_admin')

def cancel_data(request):
    return redirect('schedule_view_admin')

def appointment_view_admin(request):
    data = Appointment.objects.all()
    return render(request, 'admin/appointment_view_admin.html', {'data': data})


def appointment_approve(request, id):
    data = Appointment.objects.get(id=id)
    data.status = 1
    data.save()
    return redirect('appointment_view_admin')


def appointment_reject(request, id):
    data = Appointment.objects.get(id=id)
    data.status = 2
    data.save()
    return redirect('appointment_view_admin')



# search filter
def user_view(request):
    data = Patient.objects.all()
    userFilter = UserFilter(request.GET, queryset=data)
    data = userFilter.qs
    context = {
        'data': data,
        'userFilter': userFilter
    }
    return render(request, 'user/user_view.html', context)

def nurse_view(request):
    data = Nurse.objects.all()
    nurseFilter = NurseFilter(request.GET, queryset=data)
    data = nurseFilter.qs
    context = {
        'data': data,
        'nurseFilter': nurseFilter
    }
    return render(request, 'nurse/nurse_view.html', context)

def vaccine_view(request):
    data = Vaccine.objects.all()
    vaccineFilter = VaccineFilter(request.GET, queryset=data)
    data = vaccineFilter.qs
    context = {
        'data': data,
        'vaccineFilter': vaccineFilter
    }
    return render(request, 'admin/vaccine_view.html', context)

def hospital_view(request):
    data = Hospital.objects.all()
    hospitalFilter = HospitalFilter(request.GET, queryset=data)
    data = hospitalFilter.qs
    context = {
        'data': data,
        'hospitalFilter': hospitalFilter
    }
    return render(request, 'admin/hospital_view.html',context)


