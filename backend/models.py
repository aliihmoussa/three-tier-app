"""SQLAlchemy ORM models for the application"""
from sqlalchemy import Column, Integer, String
from database import Base


class Message(Base):
    """Message ORM model"""
    __tablename__ = 'messages'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    text = Column(String(255), nullable=False)
    
    def to_dict(self):
        """Convert message to dictionary"""
        return {
            'id': self.id,
            'text': self.text
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create message from dictionary"""
        return cls(
            id=data.get('id'),
            text=data.get('text')
        )
    
    def __repr__(self):
        return f"<Message(id={self.id}, text='{self.text}')>"
