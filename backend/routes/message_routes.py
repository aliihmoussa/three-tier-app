"""Routes Layer - API Endpoint Definitions"""
from flask import request
from controllers.message_controller import MessageController


def register_message_routes(app, controller):
    """Register all message-related routes"""
    
    @app.route('/messages', methods=['GET'])
    def get_messages():
        return controller.get_all_messages()
    
    @app.route('/messages/<int:message_id>', methods=['GET'])
    def get_message(message_id):
        return controller.get_message(message_id)
    
    @app.route('/messages', methods=['POST'])
    def create_message():
        data = request.get_json()
        return controller.create_message(data)
    
    @app.route('/messages/<int:message_id>', methods=['PUT'])
    def update_message(message_id):
        data = request.get_json()
        return controller.update_message(message_id, data)
    
    @app.route('/messages/<int:message_id>', methods=['DELETE'])
    def delete_message(message_id):
        return controller.delete_message(message_id)

