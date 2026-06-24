from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Text

from app.db.database import Base

class Plan(Base):
    __tablename__ = "plans"
    id = Column(Integer,primary_key=True,index=True)
    goal = Column(Text)
    plan_json = Column(Text)

