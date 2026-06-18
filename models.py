from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Boolean

Base = declarative_base()

class User(Base):
    __tablename__ = "users"

    id= Column(Integer, primary_key=True)

    first_name = Column(String)
    last_name = Column(String)
    email = Column(String)
    phone_number = Column(String)
    password = Column(String)
    last_login = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)