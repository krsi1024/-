from flask import Blueprint, request, jsonify
from models import db, VisitLog
from datetime import datetime, timedelta
from sqlalchemy import func

visit_bp = Blueprint('visit', __name__)


@visit_bp.route('/record', methods=['POST'])
def record_visit():
    ip = request.remote_addr or ''
    path = request.json.get('path', '') if request.is_json else ''
    log = VisitLog(ip=ip, path=path)
    db.session.add(log)
    db.session.commit()
    return jsonify(ok=True)


@visit_bp.route('/stats', methods=['GET'])
def visit_stats():
    today = datetime.now().date()
    today_start = datetime.combine(today, datetime.min.time())
    today_count = VisitLog.query.filter(VisitLog.created_at >= today_start).count()

    week_data = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        d_start = datetime.combine(d, datetime.min.time())
        d_end = datetime.combine(d + timedelta(days=1), datetime.min.time())
        cnt = VisitLog.query.filter(VisitLog.created_at >= d_start, VisitLog.created_at < d_end).count()
        week_data.append({'date': d.strftime('%m-%d'), 'count': cnt})

    return jsonify(today=today_count, week=week_data)
