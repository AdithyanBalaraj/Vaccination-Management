from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from vaccineapp.forms import ScheduleAdd, ComplaintForm, LoginForm, NurseForm
from vaccineapp.models import Nurse, VaccineSchedule, Appointment, Complaint


def schedule_add(request):
        form = ScheduleAdd()
        n = request.user
        d = Nurse.objects.filter(user=n).first()
        u = d.hospital
        if request.method == 'POST':
            form = ScheduleAdd(request.POST)
            if form.is_valid():
                obj = form.save(commit=False)
                obj.hospital = u
                obj.save()
                messages.info(request, 'Schedule Added Successfully')
                return redirect('nurse_dashboard1')
        return render(request, 'nurse/schedule_add.html', {'form': form})

def schedule_view(request):

    nurse = Nurse.objects.get(user=request.user)

    data = VaccineSchedule.objects.filter(hospital=nurse.hospital)

    return render(request, 'nurse/schedule_view.html', {'data': data})

def schedule_update(request,id):
    data = VaccineSchedule.objects.get(id=id)
    if request.method == 'POST':
        up_form = ScheduleAdd(request.POST,instance=data)
        if up_form.is_valid():
            up_form.save()
            return redirect('schedule_view')
    else:
        up_form = ScheduleAdd(instance = data)
    return render(request, 'nurse/schedule_update.html', {'up_form': up_form})


def schedule_delete(request,id):
    data = VaccineSchedule.objects.get(id=id)
    data.delete()
    return redirect('schedule_view')

def complaint_form_nurse(request):
    form = ComplaintForm()
    u = request.user
    if request.method == 'POST':
        form = ComplaintForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = u
            obj.save()
            messages.info(request, 'Complaint successfully registered')
            return redirect('nurse_dashboard1')
    return render (request, 'nurse/complaint_form_nurse.html', {'form': form})



@login_required(login_url='login_page')
def complaint_view_nurse(request):
    data = Complaint.objects.filter(user=request.user)
    return render(request, 'nurse/complaint_view_nurse.html', {'data': data})



def approved_view_admin(request):
    data = Appointment.objects.filter(status=1)
    return render(request,'nurse/approved_view_admin.html', {'data': data})


def vaccinated(request,id):
    data = Appointment.objects.get(id=id)
    data.vaccinated = True
    data.save()
    return redirect('approved_view_admin')

def cancelled(request,id):
    data = Appointment.objects.get(id=id)
    data.vaccinated = False
    data.save()
    return redirect('approved_view_admin')

def nurse_registration(request):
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
    return render(request, 'nurse/nurse_registration.html', {'user_form': user_form,'nurse_form': nurse_form})


