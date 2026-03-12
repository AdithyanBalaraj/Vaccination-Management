from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

from vaccineapp.forms import HospitalForm, NurseForm, LoginForm, PatientForm, VaccineForm
from vaccineapp.models import Patient, Nurse, Hospital, Vaccine


# Create your views here.
def home_page(request):
    return render(request,'index.html')
def admin_page(request):
    return render(request,'admin/admin.html')
def nurse_page(request):
    return render(request,'nurse/nurse_page.html')
def user_page(request):
    return render(request,'user/user_page.html')
def admin_dashboard(request):
    return render(request,'admin/admin_dashboard.html')
def user_dashboard(request):
    return render(request,'user/user_dashboard.html')
def nurse_dashboard(request):
    return render(request,'nurse/nurse_dashboard.html')


def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_dashboard')
            elif user.is_nurse:
                return redirect('nurse_dashboard1')
            elif user.is_user:
                return redirect('user_dashboard')
        else:
            messages.info(request, 'Invalid Credentials')
    return render(request, 'login.html')


def logout_page(request):
    logout(request)
    return redirect('home_page')


