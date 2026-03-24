from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import database
import schema
import auth

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


# 👑 ADD VEHICLE TYPE (Automobile)
@router.post("/add_automobile")
def add_automobile(
    data: schema.AutomobileCreate,
    db: Session = Depends(database.get_db),
    current_admin: models.Admin = Depends(auth.get_admin)
):

    existing = db.query(models.Automobile).filter(
        models.Automobile.model_display_name == data.model_display_name
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Vehicle type already exists")

    new_auto = models.Automobile(
        model_name=data.model_name,
        model_display_name=data.model_display_name,
        model_slug=data.model_slug,
        seating_capacity=data.seating_capacity
    )

    db.add(new_auto)
    db.commit()
    db.refresh(new_auto)

    return {"message": "Automobile added successfully"}


# 📋 GET ALL AUTOMOBILES
@router.get("/get_all_automobiles")
def get_all_automobiles(
    db: Session = Depends(database.get_db),
    current_admin: models.Admin = Depends(auth.get_admin)
):

    autos = db.query(models.Automobile).all()

    return [
        {
            "model_name": a.model_name,
            "model_display_name": a.model_display_name,
            "seating_capacity": a.seating_capacity
        }
        for a in autos
    ]


# 📋 GET ALL STUDENTS
@router.get("/get_all_students")
def get_all_students(
    db: Session = Depends(database.get_db),
    current_admin: models.Admin = Depends(auth.get_admin)
):

    students = db.query(models.Student).all()

    return [
        {
            "name": s.name,
            "roll_number": s.roll_number,
            "section": s.section,
            "Guardian_name": s.Guardian_name,
            "Guardian_contact_id": s.Guardian_contact_id,
            "student_address": s.student_address,
            "vehicle": {
                "name": s.vehicle.name,
                "contact_id": s.vehicle.contact_id,
                "vehicle_number": s.vehicle.vehicle_number
            } if s.vehicle else None
        }
        for s in students
    ]


# 📋 GET ALL TEACHERS
@router.get("/get_all_teachers")
def get_all_teachers(
    db: Session = Depends(database.get_db),
    current_admin: models.Admin = Depends(auth.get_admin)
):

    teachers = db.query(models.Teacher).all()

    return [
        {
            "name": t.name,
            "registration_number": t.registration_number,
            "email_id": t.email_id
        }
        for t in teachers
    ]


# 📋 GET ALL DRIVERS
@router.get("/get_all_drivers")
def get_all_drivers(
    db: Session = Depends(database.get_db),
    current_admin: models.Admin = Depends(auth.get_admin)
):

    drivers = db.query(models.Vehicle).all()

    return [
        {
            "name": d.name,
            "email_id": d.email_id,
            "contact_id": d.contact_id,
            "vehicle_number": d.vehicle_number,
            "Vehicle_name": d.Vehicle_name
        }
        for d in drivers
    ]


# 🔍 GET STUDENT BY SECTION + ROLL
@router.get("/get_student/{section}/{roll_number}")
def get_student(
    section: str,
    roll_number: int,
    db: Session = Depends(database.get_db),
    current_admin: models.Admin = Depends(auth.get_admin)
):

    student = db.query(models.Student).filter(
        models.Student.section == section,
        models.Student.roll_number == roll_number
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return {
        "name": student.name,
        "roll_number": student.roll_number,
        "section": student.section,
        "Guardian_name": student.Guardian_name,
        "Guardian_contact_id": student.Guardian_contact_id,
        "student_address": student.student_address,
        "vehicle": {
            "name": student.vehicle.name,
            "contact_id": student.vehicle.contact_id,
            "vehicle_number": student.vehicle.vehicle_number
        } if student.vehicle else None
    }
