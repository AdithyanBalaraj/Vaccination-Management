from django import forms
from django.contrib.auth.forms import UserCreationForm


from vaccineapp.models import Hospital, Nurse, Login, Patient, Vaccine, Complaint, VaccineSchedule, Appointment


class TimeInput(forms.TimeInput):
    input_type = 'time'

class DateInput(forms.DateInput):
    input_type = 'date'


class HospitalForm(forms.ModelForm):
    class Meta:
        model = Hospital
        fields = '__all__'

class LoginForm(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label='Password',widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password Confirmation',widget=forms.PasswordInput)
    class Meta:
        model = Login
        fields = ('username', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'autocomplete': 'new-username'
        })
        self.fields['password1'].widget.attrs.update({
            'autocomplete': 'new-password'
        })
        self.fields['password2'].widget.attrs.update({
            'autocomplete': 'new-password'
        })










class NurseForm(forms.ModelForm):
    class Meta:
        model = Nurse
        fields = ('name','place','contact','email','hospital')

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ('name','place','contact','age','email')

class VaccineForm(forms.ModelForm):
    class Meta:
        model = Vaccine
        fields = ('name','description','uses','image')



class ComplaintForm(forms.ModelForm):
    date = forms.DateField(widget=DateInput)
    class Meta:
        model = Complaint
        fields = ('subject','complaint','date')


class ScheduleAdd(forms.ModelForm):
    date = forms.DateField(widget=DateInput)
    start_time = forms.TimeField(widget=TimeInput)
    end_time = forms.TimeField(widget=TimeInput)
    class Meta:
        model = VaccineSchedule
        fields = ('date','start_time','end_time','vaccine')

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = '__all__'

