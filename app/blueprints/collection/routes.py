from flask import render_template, request, jsonify, abort
from flask_login import login_required, current_user
from app.blueprints.collection import collection_bp
from app.models.collection import Collection
from app.models.character import Character, Move
from app.extensions import db


@collection_bp.route('/')
@login_required
def index():
    char_collections = Collection.query.filter_by(
        user_id=current_user.id, item_type='character').all()
    move_collections = Collection.query.filter_by(
        user_id=current_user.id, item_type='move').all()

    char_ids = [c.item_id for c in char_collections]
    move_ids = [c.item_id for c in move_collections]

    characters = Character.query.filter(Character.id.in_(char_ids)).all() if char_ids else []
    moves = Move.query.filter(Move.id.in_(move_ids)).all() if move_ids else []

    return render_template('collection/index.html',
                           characters=characters, moves=moves)


@collection_bp.route('/add', methods=['POST'])
@login_required
def add():
    item_type = request.json.get('item_type')
    item_id = request.json.get('item_id')
    if not item_type or not item_id:
        return jsonify({'error': '缺少參數'}), 400

    existing = Collection.query.filter_by(
        user_id=current_user.id,
        item_type=item_type,
        item_id=item_id,
    ).first()

    if existing:
        db.session.delete(existing)
        db.session.commit()
        return jsonify({'added': False})
    else:
        col = Collection(user_id=current_user.id, item_type=item_type, item_id=item_id)
        db.session.add(col)
        db.session.commit()
        return jsonify({'added': True})


@collection_bp.route('/remove', methods=['POST'])
@login_required
def remove():
    item_type = request.json.get('item_type')
    item_id = request.json.get('item_id')
    existing = Collection.query.filter_by(
        user_id=current_user.id,
        item_type=item_type,
        item_id=item_id,
    ).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
    return jsonify({'removed': True})
