from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import database
import auth

router = APIRouter(
    prefix="/teacher",
    tags=["Teacher"]
)


# 📋 GET ALL STUDENTS IN A SECTION
@router.get("/section/{section}")
def get_students_by_section(
    section: str,
    db: Session = Depends(database.get_db),
    current_teacher: models.Teacher = Depends(auth.get_teacher)
):

    students = db.query(models.Student).filter(
        models.Student.section == section
    ).all()

    return [
        {
            "roll_number": s.roll_number,
            "name": s.name
        }
        for s in students
    ]


# 🔍 GET FULL STUDENT DETAILS
@router.get("/find_student/{section}/{roll_number}")
def get_student_details(
    section: str,
    roll_number: int,
    db: Session = Depends(database.get_db),
    current_teacher: models.Teacher = Depends(auth.get_teacher)
):

    student = db.query(models.Student).filter(
        models.Student.section == section,
        models.Student.roll_number == roll_number
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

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