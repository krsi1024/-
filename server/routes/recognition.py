import os
import uuid
from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Spot, TourRoute, Food, RecognitionLog
from services.resnet_service import recognize_spot

recognition_bp = Blueprint('recognition', __name__)

@recognition_bp.route('', methods=['POST'])
@jwt_required()
def recognize():
    user_id = int(get_jwt_identity())

    file = request.files.get('file')
    image_url = request.form.get('image_url', '')

    if file:
        ext = file.filename.rsplit('.', 1)[-1].lower() if '.' in file.filename else 'jpg'
        filename = f"{uuid.uuid4().hex}.{ext}"
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        image_url = request.host_url.rstrip('/') + f"/media/{filename}"
        saved_url = f"/media/{filename}"
    elif image_url:
        saved_url = image_url
    else:
        return jsonify(detail='请上传图片或提供图片URL'), 400

    spots = Spot.query.all()
    if not spots:
        return jsonify(detail='系统中暂无景点数据'), 400

    spot_names = [s.name for s in spots]
    spot_map = {s.name: s for s in spots}

    result = recognize_spot(filepath, spot_names)
    recognized_name = result.get('spot_name')
    confidence = result.get('confidence', 0)

    response_data = {
        'image_url': saved_url,
        'recognized_spot': None,
        'matched_routes': [],
        'nearby_foods': [],
        'confidence': confidence
    }

    recognized_spot_id = None
    matched_route_id = None

    if recognized_name and recognized_name in spot_map:
        spot = spot_map[recognized_name]
        recognized_spot_id = spot.id
        response_data['recognized_spot'] = spot.to_dict()

        all_routes = TourRoute.query.all()
        matched_routes = []
        for r in all_routes:
            spot_ids = [s.get('spot_id') for s in (r.spots or []) if isinstance(s, dict)]
            if spot.id in spot_ids:
                matched_routes.append(r.to_dict())

        if matched_routes:
            matched_route_id = matched_routes[0].get('id')
        response_data['matched_routes'] = matched_routes

        foods = Food.query.filter_by(spot_id=spot.id).all()
        response_data['nearby_foods'] = [f.to_dict() for f in foods]

    log = RecognitionLog(
        user_id=user_id,
        image_url=saved_url,
        recognized_spot_id=recognized_spot_id,
        matched_route_id=matched_route_id
    )
    db.session.add(log)
    db.session.commit()

    return jsonify(response_data)

@recognition_bp.route('/history', methods=['GET'])
@jwt_required()
def history():
    user_id = int(get_jwt_identity())
    logs = RecognitionLog.query.filter_by(user_id=user_id).order_by(
        RecognitionLog.created_at.desc()
    ).limit(20).all()
    return jsonify([l.to_dict() for l in logs])
