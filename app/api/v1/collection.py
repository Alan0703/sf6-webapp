from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.api.v1 import api_v1_bp
from app.models.collection import Collection
from app.extensions import db


@api_v1_bp.route('/collection', methods=['GET'])
@jwt_required()
def list_collection():
    user_id = get_jwt_identity()
    items = Collection.query.filter_by(user_id=user_id).all()
    return jsonify([
        {'id': c.id, 'item_type': c.item_type, 'item_id': c.item_id, 'note': c.note}
        for c in items
    ])


@api_v1_bp.route('/collection', methods=['POST'])
@jwt_required()
def add_collection():
    user_id = get_jwt_identity()
    data = request.get_json()
    item_type = data.get('item_type')
    item_id = data.get('item_id')

    existing = Collection.query.filter_by(
        user_id=user_id, item_type=item_type, item_id=item_id).first()
    if existing:
        return jsonify({'added': False, 'message': '已在典藏中'})

    col = Collection(user_id=user_id, item_type=item_type, item_id=item_id)
    db.session.add(col)
    db.session.commit()
    return jsonify({'added': True})


@api_v1_bp.route('/collection', methods=['DELETE'])
@jwt_required()
def remove_collection():
    user_id = get_jwt_identity()
    data = request.get_json()
    item_type = data.get('item_type')
    item_id = data.get('item_id')

    existing = Collection.query.filter_by(
        user_id=user_id, item_type=item_type, item_id=item_id).first()
    if existing:
        db.session.delete(existing)
        db.session.commit()
    return jsonify({'removed': True})
