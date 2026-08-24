from sqlalchemy import Column, Integer, String

from .database import Base


class Startup(Base):
    __tablename__ = "startups"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    industry = Column(String, nullable=True)
    team_size = Column(Integer, nullable=False)
    growth_stage = Column(String, nullable=True)
    monthly_hr_budget = Column(Integer, nullable=True)