import django_filters
from django import forms
from django_filters import CharFilter

from vaccineapp.models import Patient, Nurse, Vaccine, Hospital


class UserFilter(django_filters.FilterSet):
    name = CharFilter(field_name='name',label="", lookup_expr='icontains',widget=forms.TextInput(attrs={'placeholder':'Search Name','class':'form-control'}))
    class Meta:
        model = Patient
        fields = ('name',)

class NurseFilter(django_filters.FilterSet):
    name = CharFilter(field_name='name',label="", lookup_expr='icontains',widget=forms.TextInput(attrs={'placeholder':'Search Name','class':'form-control'}))
    class Meta:
        model = Nurse
        fields = ('name',)


class VaccineFilter(django_filters.FilterSet):
    name = CharFilter(field_name='name',label="", lookup_expr='icontains',widget=forms.TextInput(attrs={'placeholder':'Search Name','class':'form-control'}))
    class Meta:
        model = Vaccine
        fields = ('name',)

class HospitalFilter(django_filters.FilterSet):
    name = CharFilter(field_name='name',label="", lookup_expr='icontains',widget=forms.TextInput(attrs={'placeholder':'Search Name','class':'form-control'}))
    class Meta:
        model = Hospital
        fields = ('name',)