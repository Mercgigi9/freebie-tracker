from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .config import Base

class Company(Base):
    __tablename__ = 'companies'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)

    
    freebies = relationship("Freebie", back_populates="company", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Company id={self.id} name='{self.name}'>"
