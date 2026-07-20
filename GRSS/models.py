from django.db import models
from datetime import timedelta

# Create your models here.
class Login(models.Model):
    email = models.EmailField()
    password = models.CharField(max_length=100)
    usertype = models.CharField(max_length=20)
    login_status =models.IntegerField(default=0)
    
class User(models.Model):
    name = models.CharField(max_length=100)
    contact =models.IntegerField()
    loginid = models.ForeignKey(Login,on_delete=models.CASCADE)
    uhn_id = models.CharField(max_length=100,null=True,blank=True)

    def save(self, *args, **kwargs):

        if not self.uhn_id:
          
            last_patient = User.objects.all().order_by('uhn_id').last()
            if last_patient:
                last_number = int(last_patient.uhn_id)
                new_patient_id = str(last_number + 1).zfill(6)
            else:
               
                new_patient_id = '000001'
                
            self.uhn_id = new_patient_id

        super().save(*args, **kwargs)

class Hospital(models.Model):
    hospital_name = models.CharField(max_length=200)
    address = models.TextField()
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    contact = models.IntegerField()
    loginid = models.ForeignKey(Login,on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.hospital_name}"


class  Doctor(models.Model):
    Name = models.CharField(max_length=100)
    Gender = models.CharField(max_length=20)
    Address = models.CharField(max_length=200)
    Dob = models.DateField()
    Specialization = models.CharField(max_length=200)
    Hospitals = models.ForeignKey(Hospital,on_delete=models.CASCADE)
    Experience = models.TextField(max_length=200)
    Qualification = models.TextField(max_length=300)
    Contact = models.IntegerField()
    loginid =models.ForeignKey(Login,on_delete=models.CASCADE)
    consult_fee=models.IntegerField(default=0)
    def __str__(self):
        return f"{self.Name}"
    
class Appointment(models.Model):
    doctor_id =models.ForeignKey(Doctor,on_delete=models.CASCADE)
    user_id = models.ForeignKey(User,on_delete=models.CASCADE,related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    payment_status= models.IntegerField(default=0)
    current_date = models.DateField(auto_now_add=True)
    prescription= models.TextField(max_length=500)
    appointment_status = models.IntegerField(default=0) 
    DURATION = timedelta(minutes=30)  # 0 for pending, 1 for confirmed, 2 for cancelled
    

class Payment(models.Model):
    Appointmentid = models.ForeignKey(Appointment,on_delete=models.CASCADE)
    account_holder_name = models.CharField(max_length=200) 
    card_no =models.IntegerField()
    cvv_no=models.IntegerField()
    expiry_date=models.CharField(max_length=20)
    current_date=models.DateField(auto_now_add=True)

class Complaint(models.Model):
    complaint = models.TextField(max_length=500)
    current_date = models.DateField(auto_now=True)
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    reply = models.TextField(max_length=500, null=True, blank=True)   

class PatientTransfer(models.Model):
    user_id = models.ForeignKey(User, on_delete=models.CASCADE)
    sender_hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE,related_name='sender_hospital')
    receiver_hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE,related_name='receiver_hospital')
    current_date = models.DateField(auto_now_add=True)
    cancel_status = models.IntegerField(default=0)
    


    


    

    
        
