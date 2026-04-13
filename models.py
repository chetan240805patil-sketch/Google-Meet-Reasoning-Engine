from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
import json
from database import Base

def safe_parse_json(data, default=[]):
    """Safely parse JSON string or return default value"""
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        return data
    if isinstance(data, str):
        try:
            return json.loads(data)
        except (json.JSONDecodeError, ValueError):
            try:
                import ast
                return ast.literal_eval(data)
            except (ValueError, SyntaxError):
                return default
    return default

class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    transcript = Column(Text)
    summary = Column(Text)
    decisions = Column(Text)
    actions = Column(Text)
    conflicts = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "filename": self.filename,
            "transcript": self.transcript,
            "summary": self.summary,
            "decisions": safe_parse_json(self.decisions, []),
            "actions": safe_parse_json(self.actions, []),
            "conflicts": safe_parse_json(self.conflicts, []),
            "created_at": str(self.created_at)
        }
