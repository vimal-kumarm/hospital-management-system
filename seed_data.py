"""
seed_data.py — Populate the Hospital Management System with sample data.

Usage:
    python manage.py shell < seed_data.py
"""

from django.contrib.auth.models import User
from hms_app.models import Department, Doctor, Patient

print("Seeding sample data...")

# Departments
dept_names = ["Cardiology", "Neurology", "Orthopedics", "Pediatrics", "General Medicine"]
departments = {}
for name in dept_names:
    dept, _ = Department.objects.get_or_create(name=name, defaults={"description": f"{name} department"})
    departments[name] = dept

# Doctors
doctor_data = [
    ("dr_arjun", "Arjun", "Kumar", "Cardiology", "MBBS, MD Cardiology", 8, 500),
    ("dr_meera", "Meera", "Iyer", "Neurology", "MBBS, DM Neurology", 6, 600),
    ("dr_ravi", "Ravi", "Shankar", "Orthopedics", "MBBS, MS Ortho", 10, 450),
]

for username, first, last, dept_name, qualification, exp, fee in doctor_data:
    user, created = User.objects.get_or_create(
        username=username, defaults={"first_name": first, "last_name": last, "email": f"{username}@hospital.com"}
    )
    if created:
        user.set_password("doctor@123")
        user.save()
    Doctor.objects.get_or_create(
        user=user,
        defaults={
            "department": departments[dept_name],
            "specialization": dept_name,
            "phone": "9999999999",
            "qualification": qualification,
            "experience_years": exp,
            "consultation_fee": fee,
            "available": True,
        },
    )

# Sample patient
patient_user, created = User.objects.get_or_create(
    username="patient1", defaults={"email": "patient1@example.com"}
)
if created:
    patient_user.set_password("patient@123")
    patient_user.save()

Patient.objects.get_or_create(
    user=patient_user,
    defaults={
        "full_name": "Test Patient",
        "age": 28,
        "gender": "M",
        "phone": "8888888888",
        "blood_group": "O+",
        "address": "Salem, Tamil Nadu",
    },
)

print("Done! Sample doctors, departments, and a patient have been created.")
print("Doctor logins: dr_arjun / dr_meera / dr_ravi  (password: doctor@123)")
print("Patient login: patient1  (password: patient@123)")
