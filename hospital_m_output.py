
from hospital_m_detail import Patient


p1 = Patient(
    patientid='p_101',
    patientname='abhishek',
    patientage=22,
    disease='Heart disease',
    consultationfee=500,
    medicinefee=1500,

    doctorid='doc_201',
    doctorname='Dr. Sagar',
    specialization='MBBS,MS',

    departmentid='d_301',
    departmentname='Cardiology',

    hospitalid='h_401',
    hospitalname='Nandanvan_Hospital',
    hospitallocation='Amravti'   )


print (p1.get_hospital_details())
print(p1.get_department_details())
print(p1.get_doctor_details())
print(p1.get_patient_details())
print(p1.calculate_total_bill())