import os
from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from models import db, User

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    CORS(app, supports_credentials=True)
    db.init_app(app)
    JWTManager(app)

    from routes.auth import auth_bp
    from routes.spot import spot_bp
    from routes.tour_route import route_bp
    from routes.food import food_bp
    from routes.recognition import recognition_bp
    from routes.weather import weather_bp
    from routes.visit import visit_bp

    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(spot_bp, url_prefix='/api/spots')
    app.register_blueprint(route_bp, url_prefix='/api/routes')
    app.register_blueprint(food_bp, url_prefix='/api/foods')
    app.register_blueprint(recognition_bp, url_prefix='/api/recognition')
    app.register_blueprint(weather_bp, url_prefix='/api/weather')
    app.register_blueprint(visit_bp, url_prefix='/api/visit')

    @app.route('/media/<path:filename>')
    def media(filename):
        return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

    with app.app_context():
        db.create_all()
        if not User.query.filter_by(role='admin').first():
            admin = User(phone='admin', nickname='管理员', role='admin')
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=8000, debug=True)
