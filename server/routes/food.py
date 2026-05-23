from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User, Food

food_bp = Blueprint('food', __name__)

def admin_required():
    user = User.query.get(int(get_jwt_identity()))
    if not user or user.role != 'admin':
        return None
    return user

@food_bp.route('', methods=['GET'])
def list_foods():
    keyword = request.args.get('keyword', '')
    category = request.args.get('category', '')
    spot_id = request.args.get('spot_id', '', type=str)
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 20, type=int)

    query = Food.query
    if keyword:
        query = query.filter(Food.name.like(f'%{keyword}%'))
    if category:
        query = query.filter_by(category=category)
    if spot_id:
        query = query.filter_by(spot_id=int(spot_id))

    query = query.order_by(Food.created_at.desc())
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return jsonify(total=total, items=[f.to_dict() for f in items])

@food_bp.route('/<int:food_id>', methods=['GET'])
def get_food(food_id):
    food = Food.query.get_or_404(food_id)
    return jsonify(food.to_dict())

@food_bp.route('', methods=['POST'])
@jwt_required()
def create_food():
    if not admin_required():
        return jsonify(detail='无权限'), 403

    data = request.get_json()
    food = Food(
        name=data['name'],
        description=data.get('description', ''),
        images=data.get('images', []),
        longitude=data['longitude'],
        latitude=data['latitude'],
        spot_id=data.get('spot_id'),
        category=data.get('category', ''),
        price_range=data.get('price_range', '')
    )
    db.session.add(food)
    db.session.commit()
    return jsonify(food.to_dict()), 201

@food_bp.route('/<int:food_id>', methods=['PUT'])
@jwt_required()
def update_food(food_id):
    if not admin_required():
        return jsonify(detail='无权限'), 403

    food = Food.query.get_or_404(food_id)
    data = request.get_json()
    food.name = data.get('name', food.name)
    food.description = data.get('description', food.description)
    food.images = data.get('images', food.images)
    food.longitude = data.get('longitude', food.longitude)
    food.latitude = data.get('latitude', food.latitude)
    food.spot_id = data.get('spot_id', food.spot_id)
    food.category = data.get('category', food.category)
    food.price_range = data.get('price_range', food.price_range)
    db.session.commit()
    return jsonify(food.to_dict())

@food_bp.route('/<int:food_id>', methods=['DELETE'])
@jwt_required()
def delete_food(food_id):
    if not admin_required():
        return jsonify(detail='无权限'), 403

    food = Food.query.get_or_404(food_id)
    db.session.delete(food)
    db.session.commit()
    return jsonify(message='删除成功')

@food_bp.route('/all', methods=['GET'])
def all_foods():
    foods = Food.query.order_by(Food.created_at.desc()).all()
    return jsonify([f.to_dict() for f in foods])

@food_bp.route('/by-spot/<int:spot_id>', methods=['GET'])
def foods_by_spot(spot_id):
    foods = Food.query.filter_by(spot_id=spot_id).all()
    return jsonify([f.to_dict() for f in foods])
