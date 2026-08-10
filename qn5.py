class Patient:
   hospital_name = "CityCare Hospital" 
   def __init__(self,patient_id,name,age,admitted_days,daily_charge):
      
    
      self.patient_id=patient_id
      self.name=name
      self.age=age
      self.admitted_days=admitted_days
      self.daily_charge=daily_charge
   def calculate_bill(self):
      total_bill= self. admitted_days * self.daily_charge
      return total_bill
   @classmethod
   def change_hospital_name(cls,new_name):
      cls.hospital_name=new_name
   @staticmethod
   def is_senior(age):
      if age>=60:
         return True
      else:
         return False
   def __str__(self):
      patient_details= (f"Hospital: {Patient.hospital_name}\n"
                f"Patient ID: {self.patient_id}\n"
                f"Name: {self.name}\n"
                f"Age: {self.age}\n"
                f"Admitted Days: {self.admitted_days}\n"
                f"Daily Charge: {self.daily_charge}")
      return patient_details
 
objPatient1 = Patient(101, "Rahul", 65, 5, 2500)
objPatient2 = Patient(102, "Anjali", 30, 3, 1800)   
print(objPatient1)
print("Total Bill =", objPatient1.calculate_bill())
print("Senior Citizen =",Patient.is_senior(objPatient1.age))

print()

print(objPatient2)
print("Total Bill =", objPatient2.calculate_bill())
print("Senior Citizen =",Patient.is_senior(objPatient2.age) )

print()

Patient.change_hospital_name("Apollo Hospital")

print("New Hospital Name:", Patient.hospital_name)

   
   

      
        
