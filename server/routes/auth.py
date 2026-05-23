from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import db, User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    phone = data.get('phone', '').strip()
    password = data.get('password', '').strip()
    nickname = data.get('nickname', '').strip() or phone

    if not phone or not password:
        return jsonify(detail='手机号和密码不能为空'), 400

    if User.query.filter_by(phone=phone).first():
        return jsonify(detail='该手机号已注册'), 400

    user = User(phone=phone, nickname=nickname, role='user')
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    token = create_access_token(identity=str(user.id))
    return jsonify(token=token, user=user.to_dict())

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    phone = data.get('phone', '').strip()
    password = data.get('password', '').strip()

    user = User.query.filter_by(phone=phone).first()
    if not user or not user.check_password(password):
        return jsonify(detail='手机号或密码错误'), 401

    if not user.is_active:
        return jsonify(detail='账号已被禁用'), 403

    token = create_access_token(identity=str(user.id))
    return jsonify(token=token, user=user.to_dict())

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    user = User.query.get(int(get_jwt_identity()))
    if not user:
        return jsonify(detail='用户不存在'), 404
    return jsonify(user.to_dict())

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    return jsonify(message='已退出登录')
