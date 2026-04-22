from django.shortcuts import render, redirect
from . import forms, models
from django.contrib.auth.models import Group
from django.contrib.auth import logout
from blood import forms as bforms
from blood import models as bmodels

# ------------------ SIGNUP ------------------
def patient_signup_view(request):
    userForm = forms.PatientUserForm()
    patientForm = forms.PatientForm()
    mydict = {'userForm': userForm, 'patientForm': patientForm}

    if request.method == 'POST':
        userForm = forms.PatientUserForm(request.POST)
        patientForm = forms.PatientForm(request.POST, request.FILES)

        if userForm.is_valid() and patientForm.is_valid():
            user = userForm.save(commit=False)
            raw_password = userForm.cleaned_data['password']
            user.set_password(raw_password)
            user.save()

            patient = patientForm.save(commit=False)
            patient.user = user
            patient.bloodgroup = patientForm.cleaned_data['bloodgroup']
            patient.save()

            my_patient_group = Group.objects.get_or_create(name='PATIENT')
            my_patient_group[0].user_set.add(user)

            return redirect('patientlogin')

    return render(request, 'patient/patientsignup.html', context=mydict)


# ------------------ DASHBOARD ------------------
def patient_dashboard_view(request):
    patient = models.Patient.objects.get(user_id=request.user.id)

    context = {
        'requestpending': bmodels.BloodRequest.objects.filter(request_by_patient=patient, status='Pending').count(),
        'requestapproved': bmodels.BloodRequest.objects.filter(request_by_patient=patient, status='Approved').count(),
        'requestmade': bmodels.BloodRequest.objects.filter(request_by_patient=patient).count(),
        'requestrejected': bmodels.BloodRequest.objects.filter(request_by_patient=patient, status='Rejected').count(),
    }

    return render(request, 'patient/patient_dashboard.html', context=context)


# ------------------ MAKE REQUEST ------------------
def make_request_view(request):
    request_form = bforms.RequestForm()

    if request.method == 'POST':
        request_form = bforms.RequestForm(request.POST)

        if request_form.is_valid():
            blood_request = request_form.save(commit=False)
            blood_request.bloodgroup = request_form.cleaned_data['bloodgroup']

            patient = models.Patient.objects.get(user_id=request.user.id)
            blood_request.request_by_patient = patient
            blood_request.save()

            return redirect('my-request')

    return render(request, 'patient/makerequest.html', {'request_form': request_form})


# ------------------ VIEW REQUEST ------------------
def my_request_view(request):
    patient = models.Patient.objects.get(user_id=request.user.id)
    blood_request = bmodels.BloodRequest.objects.filter(request_by_patient=patient)

    return render(request, 'patient/my_request.html', {'blood_request': blood_request})


# ------------------ LOGOUT (FINAL FIX) ------------------
def logout_view(request):
    logout(request)
    return redirect('/')   # redirect to home page