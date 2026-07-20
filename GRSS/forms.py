from django import forms
from.models import*
from django.utils.timezone import make_aware
from datetime import datetime, timedelta

class UserForm(forms.ModelForm):
    name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter full name'
        }),
        label="Full Name"
    )
    
    contact = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter phone number'
        }),
        label="Phone Number"
    )

    class Meta:
        model = User
        fields = ['name', 'contact']
        labels = {
            'name': 'Full Name',
            'contact': 'Phone Number'
        }

class LoginForm(forms.ModelForm):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter email address',
            'autocomplete': 'email'
        }),
        label="Email Address"
    )
    
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password',
            'autocomplete': 'current-password'
        }),
        label="Password"
    )

    class Meta:
        model = Login
        fields = ['email', 'password']
        labels = {
            'email': 'Email Address',
            'password': 'Password'
        }

class HospitalForm(forms.ModelForm):
    hospital_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter hospital name'
        }),
        label="Hospital Name"
    )
    
    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter full address',
            'rows': 3
        }),
        label="Full Address"
    )
    
    state = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter state'
        })
    )
    
    district = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter district'
        })
    )
    
    city = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter city'
        })
    )
    
    contact = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter contact number'
        }),
        label="Contact Number"
    )

    class Meta:
        model = Hospital
        fields = ['hospital_name', 'address', 'state', 'district', 'city', 'contact']
        labels = {
            'hospital_name': 'Hospital Name',
            'contact': 'Contact Number'
        }

class DoctorForm(forms.ModelForm):
    Name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter doctor name'
        }),
        label="Doctor Name"
    )
    
    Gender = forms.ChoiceField(
        choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')],
        widget=forms.Select(attrs={'class': 'form-control'}),
        label="Gender"
    )
    
    Address = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter address',
            'rows': 3
        }),
        label="Full Address"
    )
    
    Dob = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        }),
        label="Date of Birth"
    )
    
    Specialization = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter specialization'
        }),
        label="Specialization"
    )
    
    
    
    Experience = forms.IntegerField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Years of experience'
        }),
        label="Experience (years)"
    )
    
    Qualification = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter qualifications'
        }),
        label="Qualifications"
    )
    
    Contact = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter contact number'
        }),
        label="Contact Number"
    )

    class Meta:
        model = Doctor
        fields = ['Name', 'Gender', 'Address', 'Dob', 'Specialization', 
                 'Hospitals', 'Experience', 'Qualification', 'Contact']
        labels = {
            'Dob': 'Date of Birth',
            'Contact': 'Contact Number'
        }

class CustomloginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())


class AppointmentForm(forms.ModelForm):
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
        }),
        label="Appointment Date"
    )
    
    time = forms.TimeField(
        widget=forms.TimeInput(attrs={
            'class': 'form-control',
            'type': 'time',
        }),
        label="Appointment Time"
    )

    class Meta:
        model = Appointment
        fields = ['date', 'time']

    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get("date")
        time = cleaned_data.get("time")
        doctor = self.initial.get("doctor")  # we’ll pass doctor in the view

        if date and time and doctor:
            start_time = datetime.combine(date, time)
            end_time = start_time + Appointment.DURATION

            overlapping = Appointment.objects.filter(
                doctor_id=doctor,
                date=date,
                time__gte=(start_time - Appointment.DURATION).time(),
                time__lt=end_time.time()
            )

            if overlapping.exists():
                raise forms.ValidationError("This time slot is already booked. Please choose another.")
        
        return cleaned_data

class PaymentForm(forms.ModelForm):
    account_holder_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter account holder name',
            'autocomplete': 'cc-name'
        }),
        label="Account Holder Name"
    )
    
    card_no = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter card number',
            'autocomplete': 'cc-number'
        }),
        label="Card Number"
    )
    
    cvv_no = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter CVV',
            'autocomplete': 'cc-csc'
        }),
        label="CVV"
    )
    
    expiry_date = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'MM/YY',
            'autocomplete': 'cc-exp'
        }),
        label="Expiry Date"
    )

    class Meta:
        model = Payment
        fields = ['account_holder_name', 'card_no', 'cvv_no', 'expiry_date']
        labels = {
            'account_holder_name': 'Account Holder Name',
            'card_no': 'Card Number',
            'cvv_no': 'CVV',
            'expiry_date': 'Expiry Date'
        }

class PrescriptionForm(forms.ModelForm):
    prescription = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 6,
            'placeholder': 'Enter prescription details here...'
        }),
       
    )

    class Meta:
        model = Appointment
        fields = ['prescription']
        labels = {
            'prescription': 'Doctor\'s Prescription',
        }

class ComplaintForm(forms.ModelForm):
    complaint = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Describe your complaint here...'
        }),
        label="Your Complaint"
    )

    class Meta:
        model = Complaint
        fields = ['complaint']
        labels = {
            'complaint': 'Complaint Details',
        }

class ComplaintReplyForm(forms.ModelForm):
    reply = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 4,
            'placeholder': 'Enter your official reply here...'
        }),
        label="Official Reply"
    )

    class Meta:
        model = Complaint
        fields = ['reply']
        labels = {
            'reply': 'Official Reply',
        }