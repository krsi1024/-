from flask import Blueprint, jsonify
from services.weather_service import get_weather_tides

weather_bp = Blueprint('weather', __name__)


@weather_bp.route('', methods=['GET'])
def weather_tides():
    data = get_weather_tides()
    return jsonify(data)
