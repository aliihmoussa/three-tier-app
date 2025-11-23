"""Service Layer - Business Logic for Messages"""
from data_access import MessageDataAccess
from models import Message


class MessageService:
    """Business logic for message operations"""
    
    def __init__(self):
        self.data_access = MessageDataAccess()
    
    def get_all_messages(self):
        try:
            messages = self.data_access.get_all_messages()
            return messages
        except Exception as e:
            raise Exception(f"Failed to retrieve messages: {str(e)}")
    
    def get_message_by_id(self, message_id):
        if not message_id or message_id <= 0:
            raise ValueError("Invalid message ID")
        
        try:
            message = self.data_access.get_message_by_id(message_id)
            if message is None:
                return None
            return message
        except Exception as e:
            raise Exception(f"Failed to retrieve message: {str(e)}")
    
    def create_message(self, text):
        if not text or not text.strip():
            raise ValueError("Message text cannot be empty")
        
        text = text.strip()
        
        if len(text) > 255:
            raise ValueError("Message text cannot exceed 255 characters")
        
        try:
            message = self.data_access.create_message(text)
            return message
        except Exception as e:
            raise Exception(f"Failed to create message: {str(e)}")
    
    def update_message(self, message_id, text):
        if not message_id or message_id <= 0:
            raise ValueError("Invalid message ID")
        
        if not text or not text.strip():
            raise ValueError("Message text cannot be empty")
        
        text = text.strip()
        
        if len(text) > 255:
            raise ValueError("Message text cannot exceed 255 characters")
        
        try:
            message = self.data_access.update_message(message_id, text)
            if message is None:
                return None
            return message
        except Exception as e:
            raise Exception(f"Failed to update message: {str(e)}")
    
    def delete_message(self, message_id):
        if not message_id or message_id <= 0:
            raise ValueError("Invalid message ID")
        
        try:
            deleted = self.data_access.delete_message(message_id)
            return deleted
        except Exception as e:
            raise Exception(f"Failed to delete message: {str(e)}")

