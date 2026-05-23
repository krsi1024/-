from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    nickname = db.Column(db.String(50), default='')
    avatar = db.Column(db.String(256), default='')
    role = db.Column(db.String(20), default='user')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'phone': self.phone,
            'nickname': self.nickname,
            'avatar': self.avatar,
            'role': self.role,
            'is_active': self.is_active,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class Spot(db.Model):
    __tablename__ = 'spots'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, default='')
    images = db.Column(db.JSON, default=list)
    longitude = db.Column(db.Float, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), default='')
    opening_time = db.Column(db.String(10), default='08:00')
    closing_time = db.Column(db.String(10), default='18:00')
    crowd_level = db.Column(db.Integer, default=3)
    created_at = db.Column(db.DateTime, default=datetime.now)

    foods = db.relationship('Food', backref='spot', lazy='dynamic')

    def to_dict(self):
        now_time = datetime.now().strftime('%H:%M')
        is_open = False
        if self.opening_time and self.closing_time:
            is_open = self.opening_time <= now_time <= self.closing_time
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'images': self.images or [],
            'longitude': self.longitude,
            'latitude': self.latitude,
            'category': self.category,
            'opening_time': self.opening_time,
            'closing_time': self.closing_time,
            'crowd_level': self.crowd_level,
            'is_open': is_open,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class TourRoute(db.Model):
    __tablename__ = 'tour_routes'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, default='')
    route_type = db.Column(db.String(50), nullable=False)
    spots = db.Column(db.JSON, default=list)
    cover_image = db.Column(db.String(256), default='')
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'route_type': self.route_type,
            'spots': self.spots or [],
            'cover_image': self.cover_image,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class Food(db.Model):
    __tablename__ = 'foods'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, default='')
    images = db.Column(db.JSON, default=list)
    longitude = db.Column(db.Float, nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    spot_id = db.Column(db.Integer, db.ForeignKey('spots.id'), nullable=True)
    category = db.Column(db.String(50), default='')
    price_range = db.Column(db.String(50), default='')
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'images': self.images or [],
            'longitude': self.longitude,
            'latitude': self.latitude,
            'spot_id': self.spot_id,
            'spot_name': self.spot.name if self.spot else None,
            'category': self.category,
            'price_range': self.price_range,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }

class RecognitionLog(db.Model):
    __tablename__ = 'recognition_logs'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    image_url = db.Column(db.String(256), default='')
    recognized_spot_id = db.Column(db.Integer, db.ForeignKey('spots.id'), nullable=True)
    matched_route_id = db.Column(db.Integer, db.ForeignKey('tour_routes.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    user = db.relationship('User', backref='recognition_logs')
    recognized_spot = db.relationship('Spot', backref='recognition_logs')
    matched_route = db.relationship('TourRoute', backref='recognition_logs')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'image_url': self.image_url,
            'recognized_spot_id': self.recognized_spot_id,
            'recognized_spot_name': self.recognized_spot.name if self.recognized_spot else None,
            'matched_route_id': self.matched_route_id,
            'matched_route_name': self.matched_route.name if self.matched_route else None,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }


class VisitLog(db.Model):
    __tablename__ = 'visit_logs'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ip = db.Column(db.String(50), default='')
    path = db.Column(db.String(256), default='')
    created_at = db.Column(db.DateTime, default=datetime.now)


class WeatherTide(db.Model):
    __tablename__ = 'weather_tides'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    date = db.Column(db.Date, nullable=False, unique=True, index=True)
    weather = db.Column(db.String(50), default='')
    temp_high = db.Column(db.Integer, default=0)
    temp_low = db.Column(db.Integer, default=0)
    wind = db.Column(db.String(50), default='')
    humidity = db.Column(db.Integer, default=0)
    high_tide_1 = db.Column(db.String(10), default='')
    low_tide_1 = db.Column(db.String(10), default='')
    high_tide_2 = db.Column(db.String(10), default='')
    low_tide_2 = db.Column(db.String(10), default='')
    tide_height_high = db.Column(db.Float, default=0)
    tide_height_low = db.Column(db.Float, default=0)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'date': self.date.strftime('%Y-%m-%d') if self.date else None,
            'weather': self.weather,
            'temp_high': self.temp_high,
            'temp_low': self.temp_low,
            'wind': self.wind,
            'humidity': self.humidity,
            'high_tide_1': self.high_tide_1,
            'low_tide_1': self.low_tide_1,
            'high_tide_2': self.high_tide_2,
            'low_tide_2': self.low_tide_2,
            'tide_height_high': self.tide_height_high,
            'tide_height_low': self.tide_height_low,
        }
