"""Routes Layer - Health Check Endpoint"""
from flask import jsonify


def register_health_routes(app):
    """Register health check routes"""
    
    @app.route('/health', methods=['GET'])
    def health_check():
        return jsonify({'status': 'healthy'}), 200

