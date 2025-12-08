from datetime import datetime
import json
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship

from backend.database.database import Base


class session(Base):
    __tablename__ = "story"
    id = Column(String, primary_key=True, index=True)
    story_name = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    story_context = relationship("story_context", back_populates="story", uselist=False)

class story_context(Base):
    __tablename__ = "story_context"
    id = Column(Integer, primary_key=True, index=True)
    story_id = Column(String, ForeignKey("session.id"))
    story_context = Column(String)
    characters = Column(JSON, default=None)
    metrics = Column(JSON, default=None)
    story = relationship("session", back_populates="story_context")

class story_message(Base):
    __tablename__ = "story_message"
    id = Column(Integer, primary_key=True, index=True)
    story_id = Column(String, ForeignKey("session.id"))
    role = Column(String)
    content = Column(String)
    story = relationship("session", back_populates="story_context")