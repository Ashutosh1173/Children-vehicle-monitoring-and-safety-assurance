from pydantic import BaseModel


# 🔐 Login (for all roles)
class UserLogin(BaseModel):
    username: str
    password: str
    role: str   # driver / teacher / admin


# 🚗 Driver Registration
class Vehicle_Owner_Details(BaseModel):
    name: str
    email_id: str
    contact_id: str
    password: str
    vehicle_number: str
    vehicle_name: str


# 🚗 Driver adds student
class Student_Details_by_vehicle_owner(BaseModel):
    section: str
    roll_number: int   # MUST be int


# 👑 Admin adds vehicle type
class AutomobileCreate(BaseModel):
    model_name: str
    model_display_name: str
    model_slug: str
    seating_capacity: int


# 👨‍🏫 Teacher search (optional if needed later)
class TeacherSearchStudent(BaseModel):
    section: str
    roll_number: int