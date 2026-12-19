from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from extensions import db, limiter
from models.employee import Employee
from middleware.request_validation import validate_json

auth_bp = Blueprint("auth", __name__)


# Employee Registration
@auth_bp.route("/register", methods=["POST"])
@limiter.limit("10 per hour")
@validate_json(["name", "email", "password"])
def register():

    data = request.get_json()

    if Employee.query.filter_by(email=data["email"]).first():
        return jsonify({
            "message": "Email already exists"
        }), 409

    employee = Employee(
        name=data["name"],
        email=data["email"],
        password=generate_password_hash(data["password"])
    )

    db.session.add(employee)
    db.session.commit()

    return jsonify({
        "message": "Employee registered successfully"
    }), 201


# Employee Login
@auth_bp.route("/login", methods=["POST"])
@limiter.limit("5 per minute")
@validate_json(["email", "password"])
def login():

    data = request.get_json()

    employee = Employee.query.filter_by(
        email=data["email"]
    ).first()

    if not employee or not check_password_hash(
        employee.password, data["password"]
    ):
        return jsonify({
            "message": "Invalid email or password"
        }), 401

    token = create_access_token(identity=str(employee.id))

    return jsonify({
        "message": "Login successful",
        "access_token": token
    }), 200