from sqlalchemy import Column, Integer, Text, Boolean
from app.db.database import Base
from sqlalchemy.orm import relationship

class Plan(Base):
    __tablename__ = "plans"
    id = Column(Integer,primary_key=True,index=True)
    goal = Column(Text)
    plan_json = Column(Text)
    tasks = relationship(
        "Task",
        back_populates="plan",
        cascade="all, delete-orphan"
    )
    approved = Column(
    Boolean,
    default=False
    )
