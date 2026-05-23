import os
import uuid
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User, Spot

spot_bp = Blueprint('spot', __name__)

def admin_required():
    user = User.query.get(int(get_jwt_identity()))
    if not user or user.role != 'admin':
        return None
    return user

@spot_bp.route('', methods=['GET'])
def list_spots():
    keyword = request.args.get('keyword', '')
    category = request.args.get('category', '')
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 20, type=int)

    query = Spot.query
    if keyword:
        query = query.filter(Spot.name.like(f'%{keyword}%'))
    if category:
        query = query.filter_by(category=category)

    query = query.order_by(Spot.created_at.desc())
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return jsonify(total=total, items=[s.to_dict() for s in items])

@spot_bp.route('/<int:spot_id>', methods=['GET'])
def get_spot(spot_id):
    spot = Spot.query.get_or_404(spot_id)
    return jsonify(spot.to_dict())

@spot_bp.route('', methods=['POST'])
@jwt_required()
def create_spot():
    if not admin_required():
        return jsonify(detail='无权限'), 403

    data = request.get_json()
    spot = Spot(
        name=data['name'],
        description=data.get('description', ''),
        images=data.get('images', []),
        longitude=data['longitude'],
        latitude=data['latitude'],
        category=data.get('category', ''),
        opening_time=data.get('opening_time', '08:00'),
        closing_time=data.get('closing_time', '18:00'),
        crowd_level=data.get('crowd_level', 3)
    )
    db.session.add(spot)
    db.session.commit()
    return jsonify(spot.to_dict()), 201

@spot_bp.route('/<int:spot_id>', methods=['PUT'])
@jwt_required()
def update_spot(spot_id):
    if not admin_required():
        return jsonify(detail='无权限'), 403

    spot = Spot.query.get_or_404(spot_id)
    data = request.get_json()
    spot.name = data.get('name', spot.name)
    spot.description = data.get('description', spot.description)
    spot.images = data.get('images', spot.images)
    spot.longitude = data.get('longitude', spot.longitude)
    spot.latitude = data.get('latitude', spot.latitude)
    spot.category = data.get('category', spot.category)
    spot.opening_time = data.get('opening_time', spot.opening_time)
    spot.closing_time = data.get('closing_time', spot.closing_time)
    spot.crowd_level = data.get('crowd_level', spot.crowd_level)
    db.session.commit()
    return jsonify(spot.to_dict())

@spot_bp.route('/<int:spot_id>', methods=['DELETE'])
@jwt_required()
def delete_spot(spot_id):
    if not admin_required():
        return jsonify(detail='无权限'), 403

    spot = Spot.query.get_or_404(spot_id)
    db.session.delete(spot)
    db.session.commit()
    return jsonify(message='删除成功')

@spot_bp.route('/upload', methods=['POST'])
@jwt_required()
def upload_image():
    if not admin_required():
        return jsonify(detail='无权限'), 403

    file = request.files.get('file')
    if not file:
        return jsonify(detail='请选择文件'), 400

    ext = file.filename.rsplit('.', 1)[-1].lower() if '.' in file.filename else 'jpg'
    filename = f"{uuid.uuid4().hex}.{ext}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)
    url = f"/media/{filename}"
    return jsonify(url=url)

@spot_bp.route('/all', methods=['GET'])
def all_spots():
    spots = Spot.query.order_by(Spot.created_at.desc()).all()
    return jsonify([s.to_dict() for s in spots])
