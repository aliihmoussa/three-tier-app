"""Controller Layer - Handles HTTP request/response and validation"""
from flask import jsonify
from services.message_service import MessageService


class MessageController:
    """Controller for message endpoints"""
    
    def __init__(self):
        self.service = MessageService()
    
    def get_all_messages(self):
        try:
            messages = self.service.get_all_messages()
            messages_dict = [msg.to_dict() for msg in messages]
            return jsonify(messages_dict), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def get_message(self, message_id):
        try:
            message = self.service.get_message_by_id(message_id)
            if message is None:
                return jsonify({'error': 'Message not found'}), 404
            return jsonify(message.to_dict()), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def create_message(self, request_data):
        if not request_data or 'text' not in request_data:
            return jsonify({'error': 'Text field is required'}), 400
        
        try:
            message = self.service.create_message(request_data['text'])
            return jsonify(message.to_dict()), 201
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def update_message(self, message_id, request_data):
        if not request_data or 'text' not in request_data:
            return jsonify({'error': 'Text field is required'}), 400
        
        try:
            message = self.service.update_message(message_id, request_data['text'])
            if message is None:
                return jsonify({'error': 'Message not found'}), 404
            return jsonify(message.to_dict()), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    def delete_message(self, message_id):
        try:
            deleted = self.service.delete_message(message_id)
            if not deleted:
                return jsonify({'error': 'Message not found'}), 404
            return jsonify({'message': 'Message deleted successfully'}), 200
        except ValueError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 500

