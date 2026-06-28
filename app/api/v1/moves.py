from flask import jsonify
from app.api.v1 import api_v1_bp
from app.models.character import Move, FrameData


@api_v1_bp.route('/moves/<int:id>/frames', methods=['GET'])
def get_move_frames(id):
    move = Move.query.get_or_404(id)
    if not move.frame_data:
        return jsonify({'error': '幀數資料尚未建立'}), 404
    data = move.to_dict()
    return jsonify(data)
