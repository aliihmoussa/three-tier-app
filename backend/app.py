from flask import Flask
from flask_cors import CORS
from controllers.message_controller import MessageController
from routes.message_routes import register_message_routes
from routes.health_routes import register_health_routes

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

message_controller = MessageController()
register_message_routes(app, message_controller)
register_health_routes(app)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
