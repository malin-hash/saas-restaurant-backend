from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.services.User_service import UserService
from app.middleware import get_current_user

user_bp = Blueprint('user', __name__)
@user_bp.route('/register', methods=['POST'])
def register_user():
    current_user = get_current_user()
    data = request.get_json()
    return UserService.register_user(data, current_user)

@user_bp.route('/login', methods=['POST'])
def login_user():
    data = request.get_json()
    result, status_code =  UserService.login_user(data)
    return jsonify(result), status_code
    

@user_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_user_profile():
    current_user = get_current_user()
    return UserService.get_user_profile(current_user)

@user_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_user_profile():
    current_user = get_current_user()
    data = request.get_json()
    return UserService.update_user_profile(current_user, data)

@user_bp.route('/users', methods=['GET'])
@jwt_required()
def list_users():
    current_user = get_current_user()
    return UserService.list_users(current_user)

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    current_user = get_current_user()
    return UserService.delete_user(current_user, user_id)

