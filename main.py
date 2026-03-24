from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
import database

from routers import teacher, admin, vehicle
import auth


# 🔧 Create tables
models.Base.metadata.create_all(bind=database.engine)


app = FastAPI()


# 🌐 Enable CORS (IMPORTANT for frontend JS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 📌 Include routers
app.include_router(auth.router)
app.include_router(teacher.router)
app.include_router(admin.router)
app.include_router(vehicle.router)


# 🧪 Test route
@app.get("/")
def root():
    return {"message": "Server is running"}