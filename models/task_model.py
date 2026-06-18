from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship

from config.database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(255), nullable=False)

    description = Column(Text, nullable=True)

    priority = Column(String(20), nullable=False)

    status = Column(String(20), default="pendiente")

    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User")