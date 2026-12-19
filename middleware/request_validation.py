from flask import request, jsonify
from functools import wraps


def validate_json(required_fields):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            if not request.is_json:
                return jsonify({
                    "error": "Invalid Content-Type",
                    "message": "Please send data in JSON format"
                }), 415

            data = request.get_json(silent=True)

            if not isinstance(data, dict):
                return jsonify({
                    "error": "Invalid JSON",
                    "message": "Please provide valid JSON data"
                }), 400

            missing_fields = [
                field for field in required_fields
                if not data.get(field)
            ]

            if missing_fields:
                return jsonify({
                    "error": "Missing Fields",
                    "message": "Required fields are missing",
                    "missing_fields": missing_fields
                }), 400

            return function(*args, **kwargs)

        return wrapper

    return decorator