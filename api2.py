from fastapi import FastAPI, Header, HTTPException
from database import SessionLocal
from models import User
from datetime import datetime

API_KEY="your_api_key_here"

app = FastAPI()
db = SessionLocal()

@app.get("/")
def read_root():
    return {"Hello": "World"}

from pydantic import BaseModel, EmailStr

class SignupRequest(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone_number: str
    password: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@app.post("/signup")
def signup(user: SignupRequest):
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return {"message": "User with this email already exists"}

    user_dict = user.dict()

    new_user = User(
        **user_dict,
        last_login=None,
        is_active=False
    )

    db.add(new_user)
    db.commit()

    return {
        "message": "Signup successful",
        "user": user
         }

@app.post("/login")
def login(login_data: LoginRequest):

    user = db.query(User).filter(
        User.email == login_data.email
    ).first()
    if not user:
        return {"message": "User not found"}


    if user.password != login_data.password:
        return {"message": "Invalid password"}

    user.last_login = str(datetime.now())
    user.is_active = True
    db.commit()
   
    return {
        "message": "Login successful"
        }

@app.get("/userinfo")
def userinfo(
    email: str,
    x_api_key: str = Header()
):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )
    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:
        return {"message": "User not found"}

    return {
        "id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "email": user.email,
        "phone_number": user.phone_number,
        "last_login": user.last_login,
        "is_active": user.is_active
    }

@app.post("/logout")
def logout(user_id: int):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        return {"message": "User not found"}

    user.is_active = False
    db.commit()

    return {
        "message": "Logout successful"
    }


@app.get("/users/")
def get_users():
    users = db.query(User).all()
    return users

@app.put("/users/{user_id}")
def update_user(user_id: int, user: SignupRequest):

    existing_user = db.query(User).filter(User.id == user_id).first()

    existing_user.first_name = user.first_name
    existing_user.last_name = user.last_name
    existing_user.email = user.email
    existing_user.phone_number = user.phone_number

    db.commit()

    return {"message": "User updated"}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        return {"message": "User not found"}

    db.delete(user)
    db.commit()

    return {"message": "User deleted"}



