from fastapi import FastAPI, HTTPException, Depends

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

from typing import List

from pydantic import BaseModel

import uvicorn

app = FastAPI(title= "Integration with SQL")

#DataBase Setup
engine = create_engine("sqlite:///users.db", connect_args={"check_same_thread":False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


#Database model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    role = Column(String, nullable=False)

Base.metadata.create_all(engine)

#Api checker
class UserCreate(BaseModel):
    name: str
    email: str
    role: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str

    class Config:
        from_attributes = True


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def basic_get():
    return {"Message": "FastAPi is working."}

@app.get("/users/{users_id}", response_model=UserResponse)
def get_user(users_id: int, db:Session = Depends(get_db)):
    user = db.query(User).filter(User.id == users_id).first()
    if not user:
        raise HTTPException(status_code= 404, detail="User doesnot exists.")
    return user

@app.post("/users/", response_model=UserResponse)
def user_create(user: UserCreate, db: Session = Depends(get_db)):
    checker = db.query(User).filter(User.email == user.email).first()
    if checker:
        raise HTTPException(status_code= 409, detail="User email already exists.")
    new_user = User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.put("/users/{users_id}", response_model=UserResponse)
def user_update(users_id: int, user: UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == users_id).first()
    if not db_user:
        raise HTTPException(status_code= 404, detail="User ID does not exists.")

    for field, value in user.dict().items():
        setattr(db_user, field, value)

    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/users/{users_id}")
def delete_user(users_id:int, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == users_id).first()
    if not db_user:
        raise HTTPException(status_code= 404, detail="User ID does not exists.")
    db.delete(db_user)
    db.commit()
    return {"message": f"User {users_id} was successfully deleted."}

@app.get("/users/", response_model= List[UserResponse])
def get_all(db:Session = Depends(get_db)):
    return db.query(User).all()
             

if __name__== "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000 ,reload=True)