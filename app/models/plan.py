from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Text
from sqlalchemy import relationship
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
