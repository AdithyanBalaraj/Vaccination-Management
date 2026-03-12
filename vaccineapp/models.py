from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
class Hospital(models.Model):
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    email = models.EmailField()
    def __str__(self):
        return self.name


class Login(AbstractUser):
    is_nurse = models.BooleanField(default=0)
    is_user = models.BooleanField(default=0)


class Nurse(models.Model):
    user = models.OneToOneField(Login, on_delete=models.CASCADE, related_name='nurse')
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    email = models.EmailField()
    hospital = models.ForeignKey(Hospital, on_delete=models.DO_NOTHING)

class Patient(models.Model):
    user = models.OneToOneField(Login, on_delete=models.CASCADE, related_name='patient')
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()

class Vaccine(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    uses = models.CharField()
    image = models.FileField(upload_to='uploads/')

    def __str__(self):
        return self.name


class Complaint(models.Model):
    user = models.ForeignKey(Login, on_delete=models.DO_NOTHING, related_name='complaint')
    subject = models.CharField(max_length=100)
    complaint = models.TextField()
    date = models.DateField()
    reply = models.TextField(null=True, blank=True)


class VaccineSchedule(models.Model):
    hospital = models.ForeignKey(Hospital, on_delete=models.DO_NOTHING)
    vaccine = models.ForeignKey(Vaccine, on_delete=models.DO_NOTHING)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

class Appointment(models.Model):
    user = models.ForeignKey(Patient, on_delete=models.CASCADE)
    schedule = models.ForeignKey(VaccineSchedule, on_delete=models.CASCADE)
    status = models.IntegerField(default=0)
    vaccinated = models.BooleanField(default=False)

    def __str__(self):
        return self.user


