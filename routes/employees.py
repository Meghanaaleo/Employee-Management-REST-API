from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

employee_bp = Blueprint("employee", __name__)

@employee_bp.route("/profile", methods=["GET"])
@jwt_required()
def profile():
    employee_id = get_jwt_identity()

    return jsonify({
        "message": "Employee profile accessed successfully",
        "employee_id": employee_id
    }), 200