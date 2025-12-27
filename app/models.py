from sqlalchemy import Column, Integer, String, Text, DateTime
from .database import Base
import datetime

class Page(Base):
    __tablename__ = "pages"

    id = Column(Integer, primary_key=True, index=True)
    page_slug = Column(String(100), unique=True, index=True)
    name = Column(String(255))
    url = Column(String(255))
    profile_picture = Column(Text)
    description = Column(Text)
    website = Column(String(255))
    industry = Column(String(100))
    followers_count = Column(Integer)
    head_count = Column(Integer)
    specialities = Column(Text)
    scrape_status = Column(String(20), default="PENDING")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
