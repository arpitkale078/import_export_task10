class Hospital:

    def __init__(self,hospitalid, hositalname, hospitallocation ):
        self.hospital_id = hospitalid
        self.hospital_name = hositalname   
        self.hospital_location = hospitallocation

    def get_hospital_details(self):
        return {
            'hospital id' : self.hospital_id,
            'hospital name' : self.hospital_name,
            'hospital location' : self.hospital_location

            }
    
class Department(Hospital):

    def __init__(self, departmentid, departmentname, hospitalid, hospitalname, hospitallocation):
            super().__init__(hospitalid, hospitalname, hospitallocation)
            self.department_id = departmentid
            self.department_name = departmentname
        
    def get_department_details(self):
            return {
                'department_id': self.department_id,
                'department_name': self.department_name,
                
                }
        

class Doctor(Department):
    def __init__(self, doctorid, doctorname, doctorpecialization, departmentid, departmentname, hospitalid, hospitalname, hospitallocation):
                super().__init__(departmentid, departmentname, hospitalid, hospitalname, hospitallocation)
                self.doctor_id =  doctorid
                self.doctor_name = doctorname
                self.doctor_specialization = doctorpecialization
    def get_doctor_details(self):
                return {
                    'doctor_id': self.doctor_id,
                    'doctor_name': self.doctor_name,
                    'doctor_specialization': self.doctor_specialization
                }
            
class Patient(Doctor):
    def __init__(self, patientid, patientname, disease, patientage,doctorid, doctorname, specialization, departmentid, departmentname, hospitalid, hospitalname, hospitallocation,consultationfee, medicinefee ):
                super().__init__(doctorid, doctorname, specialization, departmentid, departmentname, hospitalid, hospitalname, hospitallocation)
                self.patient_id = patientid
                self.patient_name = patientname
                self.patient_disease = disease
                self.patient_age = patientage
                self.consultation_fee = consultationfee
                self.medicine_fee = medicinefee
                self.calculate_total_bill()
    

    #def get_patient_details(self):
              #return {
                #'patient_id': self.patient_id,
                #'patient_name': self.patient_name,
                #'patient_age': self.patient_age,
                #'patient_disease': self.patient_disease,
                #'consultation_fee': self.consultation_fee,
                #'medicine_fee': self.medicine_fee,
                #'bill' : self.calculate_total_bill()
              #}

    
    def calculate_total_bill(self):
           return  (
                  self.consultation_fee +
            self.medicine_fee 
                  
           )
                  
    
    def get_patient_details(self):
           return(
                {
                    'patient_id': self.patient_id,
                    'patient_name': self.patient_name,
                    'patient_age': self.patient_age,
                    'patient_disease': self.patient_disease,
                    'consultation_fee': self.consultation_fee,
                    'medicine_fee': self.medicine_fee,
                    'total_bill': self.calculate_total_bill()
                }
           )
           