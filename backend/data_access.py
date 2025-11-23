"""Data Access Layer - Base class and message operations using SQLAlchemy"""
from contextlib import contextmanager
from database import get_db_session
from models import Message


class BaseDataAccess:
    """Base class for data access operations with session management"""
    
    @staticmethod
    @contextmanager
    def get_session():
        """Context manager for database sessions - handles commit and close"""
        session = get_db_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()


class MessageDataAccess(BaseDataAccess):
    """Data access operations for messages using SQLAlchemy"""
    
    @staticmethod
    def get_all_messages():
        """Retrieve all messages from the database"""
        try:
            with MessageDataAccess.get_session() as session:
                messages = session.query(Message).order_by(Message.id).all()
                for message in messages:
                    session.expunge(message)
                return messages
        except Exception as e:
            raise Exception(f"Error fetching messages: {str(e)}")
    
    @staticmethod
    def get_message_by_id(message_id):
        """Retrieve a single message by ID"""
        try:
            with MessageDataAccess.get_session() as session:
                message = session.query(Message).filter(Message.id == message_id).first()
                if message:
                    session.expunge(message)
                return message
        except Exception as e:
            raise Exception(f"Error fetching message: {str(e)}")
    
    @staticmethod
    def create_message(text):
        """Insert a new message into the database"""
        try:
            with MessageDataAccess.get_session() as session:
                new_message = Message(text=text)
                session.add(new_message)
                session.flush()
                session.expunge(new_message)
                return new_message
        except Exception as e:
            raise Exception(f"Error creating message: {str(e)}")
    
    @staticmethod
    def update_message(message_id, text):
        """Update an existing message in the database"""
        try:
            with MessageDataAccess.get_session() as session:
                message = session.query(Message).filter(Message.id == message_id).first()
                if message:
                    message.text = text
                    session.flush()
                    session.expunge(message)
                    return message
                return None
        except Exception as e:
            raise Exception(f"Error updating message: {str(e)}")
    
    @staticmethod
    def delete_message(message_id):
        """Delete a message from the database"""
        try:
            with MessageDataAccess.get_session() as session:
                message = session.query(Message).filter(Message.id == message_id).first()
                if message:
                    session.delete(message)
                    return True
                return False
        except Exception as e:
            raise Exception(f"Error deleting message: {str(e)}")
