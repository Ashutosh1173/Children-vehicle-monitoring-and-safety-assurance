from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status, APIRouter
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from sqlalchemy.orm import Session

import models
import database
import schema

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)

# 🔐 Security config
SECRET_KEY = "your_secret_key_here_change_it"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# 🔑 Hash password
def hash_password(password: str):
    return pwd_context.hash(password)


# 🔑 Verify password
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


# 🔐 Create JWT token
def create_access_token(data: dict):
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)


# 🔓 LOGIN (Driver / Teacher / Admin)
@router.post("/login")
def login(user: schema.UserLogin, db: Session = Depends(database.get_db)):

    role = user.role

    if role == "driver":
        db_user = db.query(models.Vehicle).filter(
            models.Vehicle.email_id == user.username
        ).first()

    elif role == "teacher":
        db_user = db.query(models.Teacher).filter(
            models.Teacher.registration_number == user.username
        ).first()

    elif role == "admin":
        db_user = db.query(models.Admin).filter(
            models.Admin.username == user.username
        ).first()

    else:
        raise HTTPException(status_code=400, detail="Invalid role")

    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect password")

    token = create_access_token({
        "id": db_user.id,
        "role": role
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# 🔓 Decode token
def decode_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )


# 🔒 DRIVER AUTH
def get_driver(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(database.get_db)
):
    payload = decode_token(token)

    if payload.get("role") != "driver":
        raise HTTPException(status_code=403, detail="Not authorized")

    driver = db.query(models.Vehicle).filter(
        models.Vehicle.id == payload.get("id")
    ).first()

    if not driver:
        raise HTTPException(status_code=404, detail="Driver not found")

    return driver


# 🔒 TEACHER AUTH
def get_teacher(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(database.get_db)
):
    payload = decode_token(token)

    if payload.get("role") != "teacher":
        raise HTTPException(status_code=403, detail="Not authorized")

    teacher = db.query(models.Teacher).filter(
        models.Teacher.id == payload.get("id")
    ).first()

    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")

    return teacher


# 🔒 ADMIN AUTH
def get_admin(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(database.get_db)
):
    payload = decode_token(token)

    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    admin = db.query(models.Admin).filter(
        models.Admin.id == payload.get("id")
    ).first()

    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")

    return admin