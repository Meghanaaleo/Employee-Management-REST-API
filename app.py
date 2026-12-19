from flask_cors import CORS
from flask import Flask, jsonify
from middleware.request_logger import register_middleware
from middleware.error_handler import register_error_handlers
from extensions import db, jwt, limiter
from config import Config

app = Flask(__name__)

CORS(app)

# Load configuration
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
jwt.init_app(app)
limiter.init_app(app)

# Create database tables
with app.app_context():
    from models import Employee
    db.create_all()

# Register middleware
register_middleware(app)
register_error_handlers(app)

# Register authentication routes
from routes.auth import auth_bp
app.register_blueprint(auth_bp, url_prefix="/api/auth")

# Register employee routes
from routes.employees import employee_bp
app.register_blueprint(employee_bp, url_prefix="/api/employees")


@app.route("/")
def home():
    return jsonify({
        "message": "Employee API is running successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)