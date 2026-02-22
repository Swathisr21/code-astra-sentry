from sqlalchemy import Column, Integer, Text, DateTime
from datetime import datetime
from app.database import Base


class Analysis(Base):
    __tablename__ = "analysis"

    id = Column(Integer, primary_key=True, index=True)

    # Original submitted code
    code = Column(Text, nullable=False)

    # Error details (stored as JSON string)
    error = Column(Text)

    # Suggested fix
    suggestion = Column(Text)

    # Static analysis result
    static_analysis = Column(Text)

    # Created timestamp
    created_at = Column(DateTime, default=datetime.utcnow)