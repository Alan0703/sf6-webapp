from flask import jsonify
from app.api.v1 import api_v1_bp
from app.services import analytics_service


@api_v1_bp.route('/analytics/characters', methods=['GET'])
def character_analytics():
    data = analytics_service.character_usage()
    return jsonify(data)
