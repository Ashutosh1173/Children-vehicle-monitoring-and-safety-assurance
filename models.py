from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email_id = Column(String, unique=True, nullable=False, index=True)
    contact_id = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)

    vehicle_number = Column(String, unique=True, nullable=False)
    Vehicle_name = Column(String, nullable=False)

    # link with automobile (for capacity)
    automobile_id = Column(Integer, ForeignKey("automobiles.id"))

    # relationships
    students = relationship("Student", back_populates="vehicle")
    automobile = relationship("Automobile", back_populates="vehicles")


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    registration_number = Column(String, unique=True, nullable=False, index=True)
    name = Column(String, nullable=False)
    email_id = Column(String, unique=True, nullable=False, index=True)
    hashed_password = Column(String, nullable=False)


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    roll_number = Column(Integer)
    section = Column(String)

    Guardian_name = Column(String)
    Guardian_contact_id = Column(String)
    student_address = Column(String)

    vehicle_owner_id = Column(Integer, ForeignKey("vehicles.id"))

    vehicle = relationship("Vehicle", back_populates="students")


class Automobile(Base):
    __tablename__ = "automobiles"

    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String)
    model_display_name = Column(String)
    model_slug = Column(String)

    # IMPORTANT: must be integer for capacity logic
    seating_capacity = Column(Integer)

    vehicles = relationship("Vehicle", back_populates="automobile")


class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)