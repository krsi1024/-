from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User, TourRoute

route_bp = Blueprint('route', __name__)

def admin_required():
    user = User.query.get(int(get_jwt_identity()))
    if not user or user.role != 'admin':
        return None
    return user

@route_bp.route('', methods=['GET'])
def list_routes():
    route_type = request.args.get('route_type', '')
    keyword = request.args.get('keyword', '')
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 20, type=int)

    query = TourRoute.query
    if route_type:
        query = query.filter_by(route_type=route_type)
    if keyword:
        query = query.filter(TourRoute.name.like(f'%{keyword}%'))

    query = query.order_by(TourRoute.created_at.desc())
    total = query.count()
    items = query.offset((page - 1) * page_size).limit(page_size).all()

    return jsonify(total=total, items=[r.to_dict() for r in items])

@route_bp.route('/<int:route_id>', methods=['GET'])
def get_route(route_id):
    route = TourRoute.query.get_or_404(route_id)
    return jsonify(route.to_dict())

@route_bp.route('', methods=['POST'])
@jwt_required()
def create_route():
    if not admin_required():
        return jsonify(detail='无权限'), 403

    data = request.get_json()
    route = TourRoute(
        name=data['name'],
        description=data.get('description', ''),
        route_type=data['route_type'],
        spots=data.get('spots', []),
        cover_image=data.get('cover_image', '')
    )
    db.session.add(route)
    db.session.commit()
    return jsonify(route.to_dict()), 201

@route_bp.route('/<int:route_id>', methods=['PUT'])
@jwt_required()
def update_route(route_id):
    if not admin_required():
        return jsonify(detail='无权限'), 403

    route = TourRoute.query.get_or_404(route_id)
    data = request.get_json()
    route.name = data.get('name', route.name)
    route.description = data.get('description', route.description)
    route.route_type = data.get('route_type', route.route_type)
    route.spots = data.get('spots', route.spots)
    route.cover_image = data.get('cover_image', route.cover_image)
    db.session.commit()
    return jsonify(route.to_dict())

@route_bp.route('/<int:route_id>', methods=['DELETE'])
@jwt_required()
def delete_route(route_id):
    if not admin_required():
        return jsonify(detail='无权限'), 403

    route = TourRoute.query.get_or_404(route_id)
    db.session.delete(route)
    db.session.commit()
    return jsonify(message='删除成功')

@route_bp.route('/all', methods=['GET'])
def all_routes():
    routes = TourRoute.query.order_by(TourRoute.created_at.desc()).all()
    return jsonify([r.to_dict() for r in routes])

@route_bp.route('/by-spot/<int:spot_id>', methods=['GET'])
def routes_by_spot(spot_id):
    routes = TourRoute.query.all()
    matched = []
    for r in routes:
        spot_ids = [s.get('spot_id') for s in (r.spots or []) if isinstance(s, dict)]
        if spot_id in spot_ids:
            matched.append(r.to_dict())
    return jsonify(matched)
