from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import database
import schema
import auth

router = APIRouter(
    prefix="/vehicle",
    tags=["Vehicle"]
)


# 🚗 REGISTER VEHICLE (Driver Signup)
@router.post("/vehicle_registration")
def vehicle_registration(
    vehicle_details: schema.Vehicle_Owner_Details,
    db: Session = Depends(database.get_db)
):

    # check if vehicle model exists
    automobile = db.query(models.Automobile).filter(
        models.Automobile.model_display_name == vehicle_details.vehicle_name
    ).first()

    if not automobile:
        raise HTTPException(status_code=404, detail="Vehicle model not found")

    # check duplicate email
    existing = db.query(models.Vehicle).filter(
        models.Vehicle.email_id == vehicle_details.email_id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # ✅ HASH PASSWORD (CRITICAL FIX)
    hashed = auth.hash_password(vehicle_details.password)

    # create vehicle (driver)
    vehicle = models.Vehicle(
        name=vehicle_details.name,
        email_id=vehicle_details.email_id,
        contact_id=vehicle_details.contact_id,
        hashed_password=hashed,   # ✅ FIXED
        vehicle_number=vehicle_details.vehicle_number,
        Vehicle_name=vehicle_details.vehicle_name,
        automobile_id=automobile.id
    )

    db.add(vehicle)
    db.commit()
    db.refresh(vehicle)

    return {"message": "Vehicle registered successfully"}


# ➕ ADD STUDENT
@router.post("/add_students")
def add_students(
    student_details: schema.Student_Details_by_vehicle_owner,
    db: Session = Depends(database.get_db),
    current_driver: models.Vehicle = Depends(auth.get_driver)
):

    student = db.query(models.Student).filter(
        models.Student.section == student_details.section,
        models.Student.roll_number == student_details.roll_number
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.vehicle_owner_id is not None:
        raise HTTPException(status_code=400, detail="Student already assigned")

    # count students
    current_count = db.query(models.Student).filter(
        models.Student.vehicle_owner_id == current_driver.id
    ).count()

    # get capacity
    capacity = current_driver.automobile.seating_capacity

    if current_count >= capacity:
        raise HTTPException(status_code=400, detail="Vehicle capacity full")

    student.vehicle_owner_id = current_driver.id

    db.commit()
    db.refresh(student)

    return {"message": "Student added successfully"}


# ❌ REMOVE STUDENT
@router.post("/delete_students")
def delete_students(
    student_details: schema.Student_Details_by_vehicle_owner,
    db: Session = Depends(database.get_db),
    current_driver: models.Vehicle = Depends(auth.get_driver)
):

    student = db.query(models.Student).filter(
        models.Student.section == student_details.section,
        models.Student.roll_number == student_details.roll_number
    ).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.vehicle_owner_id != current_driver.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    student.vehicle_owner_id = None

    db.commit()
    db.refresh(student)

    return {"message": "Student removed successfully"}


# 📋 GET ALL STUDENTS IN VEHICLE
@router.get("/get_all_students")
def get_all_students(
    db: Session = Depends(database.get_db),
    current_driver: models.Vehicle = Depends(auth.get_driver)
):

    students = db.query(models.Student).filter(
        models.Student.vehicle_owner_id == current_driver.id
    ).all()

    return [
        {
            "name": s.name,
            "roll_number": s.roll_number,
            "section": s.section
        }
        for s in students
    ]


# ✏️ EDIT DRIVER DETAILS
@router.post("/vehicle_edit")
def vehicle_edit(
    vehicle_details: schema.Vehicle_Owner_Details,
    db: Session = Depends(database.get_db),
    current_driver: models.Vehicle = Depends(auth.get_driver)
):

    current_driver.name = vehicle_details.name
    current_driver.email_id = vehicle_details.email_id
    current_driver.contact_id = vehicle_details.contact_id
    current_driver.vehicle_number = vehicle_details.vehicle_number
    current_driver.Vehicle_name = vehicle_details.vehicle_name

    # ✅ HASH PASSWORD AGAIN
    current_driver.hashed_password = auth.hash_password(vehicle_details.password)

    db.commit()
    db.refresh(current_driver)

    return {"message": "Driver details updated successfully"}