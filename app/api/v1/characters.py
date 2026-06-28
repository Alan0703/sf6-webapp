from flask import request, jsonify
from app.api.v1 import api_v1_bp
from app.models.character import Character, Move


@api_v1_bp.route('/characters', methods=['GET'])
def list_characters():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    pagination = Character.query.filter_by(is_active=True)\
        .order_by(Character.name)\
        .paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        'characters': [c.to_dict() for c in pagination.items],
        'total': pagination.total,
        'page': pagination.page,
        'pages': pagination.pages,
    })


@api_v1_bp.route('/characters/<int:id>', methods=['GET'])
def get_character(id):
    char = Character.query.get_or_404(id)
    data = char.to_dict()
    return jsonify(data)


@api_v1_bp.route('/characters/<int:id>/moves', methods=['GET'])
def get_character_moves(id):
    char = Character.query.get_or_404(id)
    moves = Move.query.filter_by(character_id=id)\
        .order_by(Move.move_type, Move.id).all()
    data = char.to_dict()
    data['moves'] = [m.to_dict() for m in moves]
    return jsonify(data)
