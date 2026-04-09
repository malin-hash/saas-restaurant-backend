from flask import Blueprint, request, jsonify
from app.services import RestaurantService

restaurant_bp = Blueprint('restaurant', __name__)
@restaurant_bp.route('/restaurants', methods=['POST'])
def create_restaurant():
    data = request.get_json()
    result, status_code = RestaurantService.create_restaurant(data)
    return jsonify(result), status_code
    
@restaurant_bp.route('/restaurants/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    result, status_code = RestaurantService.get_restaurant(restaurant_id)
    return jsonify(result), status_code

@restaurant_bp.route('/restaurants/<int:restaurant_id>', methods=['PUT'])
def update_restaurant(restaurant_id):
    data = request.get_json()
    result, status_code = RestaurantService.update_restaurant(restaurant_id, data)
    return jsonify(result), status_code

@restaurant_bp.route('/restaurants/<int:restaurant_id>', methods=['DELETE'])
def delete_restaurant(restaurant_id):
    result, status_code = RestaurantService.delete_restaurant(restaurant_id)
    return jsonify(result), status_code

@restaurant_bp.route('/restaurants', methods=['GET'])
def list_restaurants():
    result, status_code = RestaurantService.list_restaurants()
    return jsonify(result), status_code
    