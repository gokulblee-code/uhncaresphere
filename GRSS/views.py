from django.shortcuts import render,redirect,get_object_or_404
from.forms import*
from.models import *
from django.contrib import messages
from django.db.models import Q

from django.db.models import Exists, OuterRef
def landing(request):
    return render(request, 'landing.html')
def govthome(request):
    return render(request, 'govthome.html')

def landingsubheader(request):
    return render(request, 'landingsubheader.html')

def userreg(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        form1 = LoginForm(request.POST)

        if form.is_valid() and form1.is_valid():
         
            login_id = form1.save(commit=False)
            login_id.usertype='user'
            login_id.save()

         
            a = form.save(commit=False)
            a.loginid = login_id
            a.save()

            return redirect('landing')
    else:
        form = UserForm()
        form1 = LoginForm()

    return render(request, 'userreg.html', {'form': form, 'form1': form1})

def table(request):
    users=User.objects.all()
    return render(request,'admin_userlist.html',{'list':users})

def hospitalreg(request):
    if request.method ==  'POST':
        form = HospitalForm(request.POST)
        form1 = LoginForm(request.POST)

        if form.is_valid() and form1.is_valid():
            login_id = form1.save(commit=False)
            login_id.usertype='hospital'
            login_id.save()
         
            a = form.save(commit=False)
            
            a.loginid = login_id
            a.save()
             
            return redirect('landing')
    else:
        form =HospitalForm()
        form1 = LoginForm()

    return render(request, 'hospitalreg.html',{'form': form,'form1': form1})

def doctorreg(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        form1 = LoginForm(request.POST)

        if form.is_valid() and form1.is_valid():
            login_id = form1.save(commit=False)
            login_id.usertype = 'doctor'
            login_id.save()

            doctor = form.save(commit=False)
            doctor.loginid = login_id
            doctor.save()
            
            return redirect('landing')
        
    
    else:
        form = DoctorForm()
        form1 = LoginForm()

    return render(request, 'doctorreg.html', {'form': form, 'form1': form1})
     
def admin_doctorlist(request):
    doctors = Doctor.objects.all()
    return render(request, 'admin_doctorlist.html', {'doctors': doctors})

def login(request):
    if request.method=='POST':
       form=CustomloginForm(request.POST)
       print(form)
       if form.is_valid():
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']
            if email == 'govt@gmail.com' and password == 'govt123':
               return redirect('govthome')
            elif email == 'admin@gmail.com' and password == 'admin123':
               return redirect('admin_header')
            try:
                user=Login.objects.get(email=email)
                if user.password==password and user.usertype=='user':
                    request.session['user_id']=user.id
                    return redirect('userhome')
                elif user.password==password and user.usertype=='hospital':
                    request.session['hospital_id']=user.id
                    return redirect('hospitalhome')
                elif user.password==password and user.usertype=='doctor':
                    request.session['doctor_id']=user.id
                    return redirect('doctorhome')
                # 
                else:
                    messages.error(request,'Invalid email or password')
            except Login.DoesNotExist:
                messages.error(request,'user does not exist')
    else:
        form=CustomloginForm()
    return render(request,'loginform.html',{'form':form})

def userhome(request):
    return render(request, 'userhome.html')

def hospitalhome(request):
    return render(request, 'hospitalhome.html')

def doctorhome(request):
    return render(request, 'doctorhome.html')

def govtsubheader(request):
    return render(request, 'govtsubheader.html')

def doctorApprove(request,id):
    data = Login.objects.get(id=id)
    data.login_status=1
    data.save()
    return redirect('admin_doctorlist')

def doctorReject(request,id):
    data = Login.objects.get(id=id)
    data.login_status=2
    data.save()
    return redirect('admin_doctorlist')

def admin_header(request):
    return render(request, 'admin_header.html')

def admin_hospitallist(request):
    hospital = Hospital.objects.all()
    return render(request, 'admin_hospitallist.html', {'hospital': hospital})

def user_profile(request):

     id= request.session.get('user_id')
     if not id:
         return redirect('login')
     data = User.objects.get(loginid=id)
     lo_data=Login.objects.get(id=id)
     if request.method ==  'POST':
        form = UserForm(request.POST,instance=data)
        form1 = LoginForm(request.POST,instance=lo_data)

        if form.is_valid() and form1.is_valid():
            login_id = form1.save()
           
            login_id.save()
         
            a = form.save(commit=False)
            if not a.uhn_id:
                a.uhn_id = None
         
            a.save()
             
        return redirect('userhome')
     else:
        form =UserForm(instance=data)
        form1 = LoginForm(instance=lo_data)
    
        return render(request, 'User_profile.html',{'form': form,'form1': form1,'uhn_id': data.uhn_id})

def doctor_profile(request):
     id= request.session.get('doctor_id')
     if not id:
         return redirect('login')
     data =Doctor.objects.get(loginid=id)
     lo_data=Login.objects.get(id=id)
     if request.method ==  'POST':
        form = DoctorForm(request.POST,instance=data)
        form1 = LoginForm(request.POST,instance=lo_data)

        if form.is_valid() and form1.is_valid():
            login_id = form1.save()
           
            login_id.save()
         
            a = form.save(commit=False)
         
            a.save()
             
        return redirect('doctorhome')
     else:
        form =DoctorForm(instance=data)
        form1 = LoginForm(instance=lo_data)
    
        return render(request, 'doctor_profile.html',{'form': form,'form1': form1})
     
def hospital_profile(request):
     id= request.session.get('hospital_id')
     if not id:
         return redirect('login')
     data = Hospital.objects.get(loginid=id)
     lo_data=Login.objects.get(id=id)
     if request.method ==  'POST':
        form = HospitalForm(request.POST,instance=data)
        form1 = LoginForm(request.POST,instance=lo_data)

        if form.is_valid() and form1.is_valid():
            login_id = form1.save()
           
            login_id.save()
         
            a = form.save(commit=False)
         
            a.save()
             
        return redirect('hospitalhome')
     else:
        form =HospitalForm(instance=data)
        form1 = LoginForm(instance=lo_data)
    
        return render(request, 'hospital_profile.html',{'form': form,'form1': form1})
     
def hospitalsubheader(request):
    return render(request, 'hospitalsubheader.html')

def usersubheader(request):
    return render(request, 'usersubheader.html')

def doctorsubheader(request):
    return render(request, 'doctorsubheader.html')

def userhospitalsearch(request):
    query = request.GET.get('q') 
    if query:
        hospital = Hospital.objects.filter(
            Q(hospital_name__icontains=query) |
            Q(district__icontains=query) |
            Q(city__icontains=query)
        )
    else:
        hospital = Hospital.objects.all()
    return render(request, 'userhospitalsearch.html', {'hospital': hospital, 'query': query})

def hospitaldoctorlist(request, id):
    hospital = get_object_or_404(Hospital, id=id)

    doctors = Doctor.objects.filter(Hospitals=hospital).annotate(
        is_booked=Exists(
            Appointment.objects.filter(
                doctor_id=OuterRef('pk'),
                appointment_status=1
            )
        )
    )

    return render(request, 'hospitaldoctorlist.html', {
        'doctors': doctors
    })



def appointment(request, id):
    doctor_data = Doctor.objects.get(id=id)
    user_id = request.session.get('user_id')
    data = User.objects.get(loginid=user_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST, initial={'doctor': doctor_data})
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user_id = data
            appointment.doctor_id = doctor_data
            appointment.appointment_status = 1  # pending
            appointment.save()
            return redirect('payment', id=appointment.id)
    else:
        form = AppointmentForm(initial={'doctor': doctor_data})

    return render(request, 'appointment.html', {
        'form': form,
        'doctor': doctor_data
    })

def payment(request, id):
    appointment_data = Appointment.objects.get(id=id)

    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.Appointmentid = appointment_data  # FK to Appointment
            payment.save()
            return redirect('userhospitalsearch')
    else:
        form = PaymentForm()

    return render(request, 'payment.html', {'form': form})


def paymentlist(request):
    user_id = request.session.get('user_id')
    if not user_id:
         return redirect('login')
    user = get_object_or_404(User, loginid=user_id)

   
    appointments = Appointment.objects.filter(user_id=user)

    print(appointments) 

    return render(request, 'paymentlist.html', {'Payment': appointments})

def paymentcancel(request,id):
    data = Appointment.objects.get(id=id)
    data.payment_status=2
    data.save()
    return redirect('paymentlist')


def doctorappointment(request):
    doctor_login_id = request.session.get('doctor_id')
    if not doctor_login_id:
        return redirect('doctor_login') 

    doctor = get_object_or_404(Doctor, loginid=doctor_login_id)
    appointments = Appointment.objects.filter(doctor_id=doctor)

    return render(request, 'doctorappointment.html', {'appointment': appointments})


def addprescription(request, id):
    appointment = get_object_or_404(Appointment, id=id)

    if request.method == 'POST':
        form = PrescriptionForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            return redirect('doctorappointment')
        else:
            messages.error(request, 'Please fill out the form correctly.')
    else:
        form = PrescriptionForm(instance=appointment)

    return render(request, 'prescription.html', {
        'form': form,
        'appointment': appointment
    })
    
def priscriptionlist(request):
     user_id = request.session.get('doctor_id')
     if not user_id:
         return redirect('login')
     user = get_object_or_404(Doctor,loginid=user_id)
     appointments = Appointment.objects.filter(doctor_id=user)
     print(appointments) 
     return render(request, 'prescriptionview.html', {'prescriptionview': appointments})
    
def priscriptionedit(request,id):
    data =Appointment.objects.get(id=id)
    if request.method =='POST':
        form = PrescriptionForm(request.POST,instance=data)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.save()
            return redirect('priscriptionlist')
    else:
        form = PrescriptionForm(instance=data)
    return render(request,'prescriptionedit.html', {'form':form})

def priscriptiondelete(request,id):
    data =Appointment.objects.get(id=id)
    data.delete()
    return redirect('priscriptionlist')

def priscriptionviewpatient(request):
     user_id = request.session.get('user_id')
     if not user_id:
         return redirect('login')
     user = get_object_or_404(User,loginid=user_id)
     appointments = Appointment.objects.filter(user_id=user)
     print(appointments) 
     return render(request, 'priscriptionviewpatient.html', {'prescriptionview': appointments})

def logout(request):
    request.session.flush()
    return redirect('login')

def complaint(request):
    user_id = request.session.get('user_id')
    if not user_id:
         return redirect('login')
    user = get_object_or_404(User, loginid=user_id)
    if request.method == 'POST':
         form = ComplaintForm(request.POST)
         if form.is_valid():
            complaint=form.save(commit=False)
            complaint.user_id= user    
            complaint.save()
            messages.success (request, 'Complaint submitted suceesfully')
            return redirect('userhome')
    else:
        form = ComplaintForm()
    return render(request, 'complaint.html',{ 'form': form})

def complaintview(request):
    user_id = request.session.get('user_id')
    if not user_id:
         return redirect('login')
    user = get_object_or_404(User, loginid=user_id)
    complaints = Complaint.objects.filter(user_id=user)
    return render(request,'complaintview.html',{ 'Complaint': complaints})

def complaintedit(request, id):
    complaint = get_object_or_404(Complaint, id=id)
    if request.method == 'POST':
        form=ComplaintForm(request.POST,instance=complaint)
        if form.is_valid():
            form.save()
            messages.success(request,'complaint updated sucessfully')
            return redirect('complaintview')
        else:
            messages.error(request,'please fill the form')
    else:
        form = ComplaintForm(instance=complaint) 
        return render(request, 'complaintedit.html',{'form': form})
    
def complaintdelete(request, id):
    complaint = get_object_or_404(Complaint, id=id)
    complaint.delete()
    messages.success(request, 'Complaint deleted successffully')
    return redirect('complaintview')

def admin_complaintview(request):
    complaint = Complaint.objects.all()
    return render(request, 'admin_complaintview.html', {'complaint': complaint})

def complaintreply(request, id):
    complaint = get_object_or_404(Complaint, id=id)

    if request.method == 'POST':
        form = ComplaintReplyForm(request.POST)
        if form.is_valid():
            complaint.reply = form.cleaned_data['reply']
            complaint.save()
            messages.success(request, 'Reply posted successfully')
            return redirect('admin_complaintview')
    else:
        form = ComplaintReplyForm()

    return render(request, 'complaintreply.html', {'form': form})

def hospitaltransfer(request):
    hos_id = request.session.get('hospital_id')
    if not hos_id:
         return redirect('login')
    hospital_loginid = get_object_or_404(Hospital, loginid=hos_id)

    query = request.GET.get('q')
    
    if query:
        hospital = Hospital.objects.filter(
            Q(hospital_name__icontains=query) |
            Q(district__icontains=query) |
            Q(city__icontains=query)
        ).exclude(loginid=hospital_loginid.loginid)  # exclude the currently logged-in hospital
    else:
        hospital = Hospital.objects.exclude(loginid=hospital_loginid.loginid)

    return render(request, 'hospitaltransfer.html', {'hospital': hospital, 'query': query})

def appointmentlist(request,id):
    selected_hospital = get_object_or_404(Hospital, id=id)
    hos_id = request.session.get('hospital_id')
    # if not hos_id:
    #      return redirect('login')
    hospital_loginid = get_object_or_404(Hospital, loginid=hos_id)
    appointments = Appointment.objects.filter(doctor_id__Hospitals=hospital_loginid)
    patients = User.objects.filter(appointments__doctor_id__Hospitals=hospital_loginid).distinct()

    return render(request, 'appointmentlist.html', {
        'appointmentlist': appointments,
        'patients': patients,
        'selected_hospital': selected_hospital

    })


def transfer_patient(request, hid, pid):
    user = get_object_or_404(User, id=pid)
    sender_hospital = Hospital.objects.get(loginid=request.session.get('hospital_id'))
    receiver_hospital = get_object_or_404(Hospital, id=hid)
    transfer = PatientTransfer.objects.create(
        user_id=user,
        sender_hospital=sender_hospital,
        receiver_hospital=receiver_hospital
    )

    messages.success(request, 'Patient transferred successfully')
    return redirect('hospitaltransfer')       

def hospitaltransferlist(request):
    hos_id = request.session.get('hospital_id')
    if not hos_id:
         return redirect('login')
    hospital_loginid = get_object_or_404(Hospital, loginid=hos_id)
    appointments = PatientTransfer.objects.filter(sender_hospital=hospital_loginid)
    return render(request, 'hospitaltransferlist.html', {'appointments': appointments})


def transfercancel(request,id):
    data = PatientTransfer.objects.get(id=id)
    data.cancel_status=1
    data.save()
    return redirect('hospitaltransferlist')

def Patientdetails(request,id,hid):
    user = get_object_or_404(User, id=id)
    # sender_hospital = get_object_or_404(Hospital, id=request.session.get('hospital_id'))
    receiver_hospital = get_object_or_404(Hospital, id=hid)

    # Get all appointments for this patient
    appointments = Appointment.objects.filter(user_id=user)

    return render(request, 'patients_details.html', {
        'appointments': appointments,
        # 'user': user,
        # 'sender_hospital': sender_hospital,
        'receiver_hospital': receiver_hospital
    })
    




def govt_patientdetails_view(request):


 
    query = request.GET.get('q') 
    if query:
        hospital = User.objects.filter(
            Q(uhn_id__icontains=query) 
            
        )
    else:
        hospital = User.objects.all()
    

    return render(request, 'govtpatientlist.html', {'hospital': hospital,'query': query})

def govt_viewdetails(request,id):
    user = get_object_or_404(User, id=id)

   
    appointments = Appointment.objects.filter(user_id=user)

    print(appointments) 

    return render(request, 'govt_viewdetails.html', {'appointments': appointments})

    




