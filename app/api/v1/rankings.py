from flask import request, jsonify
from app.api.v1 import api_v1_bp
from app.models.player import PlayerProfile
from app.models.character import Character


@api_v1_bp.route('/rankings', methods=['GET'])
def get_rankings():
    char_id = request.args.get('character_id', type=int)
    tier = request.args.get('tier', '').strip()
    limit = request.args.get('limit', 50, type=int)

    query = PlayerProfile.query
    if char_id:
        char = Character.query.get(char_id)
        if not char:
            return jsonify({'error': '找不到該角色'}), 404
        query = query.filter_by(character_id=char_id)
    if tier:
        query = query.filter_by(tier=tier)

    players = query.order_by(PlayerProfile.lp.desc()).limit(limit).all()
    return jsonify([
        {
            'id': p.id,
            'player_name': p.player_name,
            'lp': p.lp,
            'tier': p.tier,
            'wins': p.wins,
            'losses': p.losses,
            'win_rate': p.win_rate,
            'platform': p.platform,
            'character_id': p.character_id,
        }
        for p in players
    ])
