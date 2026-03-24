# 🚍 Children Vehicle Monitoring and Safety Assurance System

A full-stack web application to manage and monitor vehicles transporting school children safely.

---

## 📌 Features

### 👨‍✈️ Driver

* Register vehicle
* Add/remove students (within capacity)
* View assigned students
* Update profile

### 👨‍🏫 Teacher

* Search students by section & roll number
* View:

  * Student details
  * Guardian details
  * Driver details

### 👑 Admin

* Add vehicle types (with seating capacity)
* View all students, teachers, and drivers

---

## 🔐 Authentication

* Role-based login:

  * Driver → email + password
  * Teacher → registration number + password
  * Admin → username + password
* JWT-based authentication
* Password hashing using bcrypt

---

## 🛠️ Tech Stack

Backend:

* FastAPI
* SQLAlchemy
* PostgreSQL

Frontend:

* HTML
* JavaScript (Fetch API)

---

## 📁 Project Structure

project/
│
├── main.py
├── models.py
├── schema.py
├── database.py
├── auth.py
│
├── routers/
│   ├── vehicle.py
│   ├── teacher.py
│   ├── admin.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── driver_dashboard.html
│   ├── driver_students.html
│   ├── driver_profile.html
│   ├── driver_signup.html
│   ├── sections.html
│   ├── students.html
│   └── help.html
│
└── .env

---

## ⚙️ Setup Instructions

1. Clone repository
   git clone https://github.com/Ashutosh1173/Children-vehicle-monitoring-and-safety-assurance.git
   cd Children-vehicle-monitoring-and-safety-assurance

2. Create virtual environment
   python -m venv fastapienv
   fastapienv\Scripts\activate

3. Install dependencies
   pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv passlib[bcrypt] python-jose

4. Configure .env file
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=your_password
   POSTGRES_HOST=localhost
   POSTGRES_PORT=5432
   POSTGRES_DB=vehicle_db

5. Create database
   CREATE DATABASE vehicle_db;

6. Run server
   uvicorn main:app --reload

7. Open frontend
   Open templates/index.html in browser

---

## 🔄 Workflow

Driver:
Signup → Login → Dashboard → Manage Students

Teacher:
Login → Select Section → View Students → View Details

Admin:
Login → Manage Vehicle Types → View Data

---

## 🚀 Future Improvements

* Live GPS tracking
* Map integration
* Notifications (SMS/Email)
* Better UI (React/Vue)

---

## 👨‍💻 Author

Ashutosh Kumar

---

## ⭐ Star this repository if you like it!
