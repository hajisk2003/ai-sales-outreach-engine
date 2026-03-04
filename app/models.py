from sqlalchemy import Column, Integer, String
from .database import Base

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String)
    website = Column(String)
    email = Column(String)
    industry = Column(String)