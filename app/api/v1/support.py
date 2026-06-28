from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.api.v1 import api_v1_bp
from app.models.support import Ticket
from app.extensions import db


@api_v1_bp.route('/support/tickets', methods=['POST'])
@jwt_required()
def create_ticket():
    user_id = get_jwt_identity()
    data = request.get_json()
    subject = data.get('subject', '').strip()
    body = data.get('body', '').strip()
    category = data.get('category', 'general')

    if not subject or not body:
        return jsonify({'error': '主旨與內容為必填'}), 400

    ticket = Ticket(user_id=user_id, subject=subject, body=body, category=category)
    db.session.add(ticket)
    db.session.commit()
    return jsonify({'id': ticket.id, 'status': ticket.status}), 201
