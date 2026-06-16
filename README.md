# 🏥 CareTrack — Hospital Management System

A full-stack **Hospital Management System** built with **Django**, SQLite, HTML/CSS/JS. Supports three roles — **Patients**, **Doctors**, and **Admin/Staff** — covering registration, doctor discovery, appointment booking, medical records, and billing.

Built as part of a Python Full Stack Developer learning roadmap (Project #9), following the same stack used in the earlier **CineMatch** Django project.

---

## ✨ Features

- **Patient Portal** — Sign up, complete profile, browse/search doctors by name or department, book appointments, view appointment status, view bills.
- **Doctor Portal** — View assigned appointments, confirm/cancel appointments, add medical records (diagnosis + prescription) after a visit, view patient history.
- **Admin Portal** — Dashboard with key stats (total doctors, patients, appointments, pending appointments), manage departments, generate bills, full Django Admin access for managing all data.
- **Core Modules** — Departments, Doctors, Patients, Appointments, Medical Records, Billing.
- **Auth** — Django's built-in authentication system (signup/login/logout), session-based.
- **Responsive UI** — Clean custom CSS, no framework dependency.

---

## 🧩 Tech Stack

| Layer       | Technology                  |
|-------------|------------------------------|
| Backend     | Python, Django 5.0           |
| Database    | SQLite (dev) — swappable to PostgreSQL |
| Frontend    | Django Templates, HTML, CSS, JS |
| Auth        | Django built-in auth         |
| Media       | Pillow (image uploads)       |

---

## 🗂️ Project Structure

```
hospital-management-system/
├── hms_project/          # Django project config (settings, urls, wsgi)
├── hms_app/               # Main app
│   ├── models.py          # Department, Doctor, Patient, Appointment, MedicalRecord, Bill
│   ├── views.py           # All views (patient/doctor/admin flows)
│   ├── forms.py           # ModelForms for all entities
│   ├── urls.py             # App URL routes
│   ├── admin.py            # Django Admin registrations
│   └── migrations/
├── templates/hms_app/      # All HTML templates
├── static/
│   ├── css/style.css
│   └── js/main.js
├── seed_data.py             # Optional script to populate sample doctors/patients
├── requirements.txt
├── manage.py
└── README.md
```

---

## 🗄️ Data Model

- **Department** — name, description
- **Doctor** — linked to `User`, department, specialization, qualification, experience, consultation fee, availability
- **Patient** — linked to `User` (optional), full name, age, gender, phone, address, blood group
- **Appointment** — patient, doctor, date, time, reason, status (Pending/Confirmed/Completed/Cancelled)
- **MedicalRecord** — linked to appointment, diagnosis, prescription, notes
- **Bill** — patient, consultation fee, medicine charges, other charges, payment status

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/vimal-kumarm/hospital-management-system.git
cd hospital-management-system
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser (for Admin Panel access)
```bash
python manage.py createsuperuser
```

### 6. (Optional) Seed sample data
Populates a few sample doctors, departments, and a test patient:
```bash
python manage.py shell < seed_data.py
```

### 7. Run the development server
```bash
python manage.py runserver
```
Visit **http://127.0.0.1:8000/**

Admin Panel: **http://127.0.0.1:8000/admin/**

---

## 👥 Demo Logins (after running `seed_data.py`)

| Role    | Username   | Password     |
|---------|------------|---------------|
| Doctor  | dr_arjun   | doctor@123    |
| Doctor  | dr_meera   | doctor@123    |
| Doctor  | dr_ravi    | doctor@123    |
| Patient | patient1   | patient@123   |

Create an Admin/Staff user via `createsuperuser` to access the Admin Dashboard and Django Admin.

---

## 🔑 Key Routes

| Route                              | Description                     |
|-------------------------------------|----------------------------------|
| `/`                                 | Homepage with featured doctors  |
| `/signup/`, `/login/`               | Authentication                  |
| `/dashboard/`                       | Role-based dashboard            |
| `/doctors/`                          | Search/browse doctors           |
| `/doctors/<id>/`                     | Doctor profile                  |
| `/doctors/<id>/book/`                | Book appointment                |
| `/patients/<id>/history/`            | Patient medical history         |
| `/departments/manage/`               | Admin: manage departments       |
| `/admin/`                             | Django Admin Panel              |

---

## 🛣️ Roadmap / Possible Extensions

- [ ] Django REST Framework API layer
- [ ] Email/SMS appointment reminders
- [ ] Doctor availability calendar / time-slot booking
- [ ] Razorpay/Stripe integration for bill payments
- [ ] Role-based permission groups instead of attribute checks
- [ ] Deploy to Render/Railway with PostgreSQL

---

## 📤 Push to GitHub

```bash
git init
git add .
git commit -m "Day X: Hospital Management System - Django Full Stack Project"
git remote add origin https://github.com/vimal-kumarm/hospital-management-system.git
git branch -M main
git push -u origin main
```

---

## 📄 License

This project is open source and available for learning purposes.

---

**Author:** Vimal Kumar M — BE CSE Final Year | [GitHub](https://github.com/vimal-kumarm) · [LinkedIn](https://www.linkedin.com/in/vimalkumar-m-1a0a812a6)
