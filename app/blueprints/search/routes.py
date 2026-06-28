from flask import render_template, request
from app.blueprints.search import search_bp
from app.models.character import Character, Move, FrameData
from app.models.player import PlayerProfile
from app.models.analytics import UsageEvent
from app.extensions import db


def _log_search(meta=''):
    try:
        from flask_login import current_user
        uid = current_user.id if current_user.is_authenticated else None
        ev = UsageEvent(event_type='search', entity_type='query', meta=meta, user_id=uid)
        db.session.add(ev)
        db.session.commit()
    except Exception:
        db.session.rollback()


@search_bp.route('/')
def general():
    q = request.args.get('q', '').strip()
    characters = []
    moves = []
    if q:
        like = f'%{q}%'
        characters = Character.query.filter(
            Character.is_active == True,
            db.or_(Character.name.ilike(like), Character.name_zh.ilike(like))
        ).limit(20).all()
        moves = Move.query.filter(
            db.or_(Move.name.ilike(like), Move.name_zh.ilike(like))
        ).limit(20).all()
        _log_search(meta=q)
    return render_template('search/results.html', q=q, characters=characters, moves=moves)


@search_bp.route('/frames')
def frames():
    page = request.args.get('page', 1, type=int)

    # 讀取篩選參數
    char_id = request.args.get('character_id', type=int)
    move_type = request.args.get('move_type', '').strip()
    startup_min = request.args.get('startup_min', type=int)
    startup_max = request.args.get('startup_max', type=int)
    block_min = request.args.get('block_adv_min', type=int)
    block_max = request.args.get('block_adv_max', type=int)
    damage_min = request.args.get('damage_min', type=int)

    query = db.session.query(FrameData, Move, Character)\
        .join(Move, FrameData.move_id == Move.id)\
        .join(Character, Move.character_id == Character.id)

    if char_id:
        query = query.filter(Move.character_id == char_id)
    if move_type:
        query = query.filter(Move.move_type == move_type)
    if startup_min is not None:
        query = query.filter(FrameData.startup_frames >= startup_min)
    if startup_max is not None:
        query = query.filter(FrameData.startup_frames <= startup_max)
    if block_min is not None:
        query = query.filter(FrameData.block_advantage >= block_min)
    if block_max is not None:
        query = query.filter(FrameData.block_advantage <= block_max)
    if damage_min is not None:
        query = query.filter(FrameData.damage >= damage_min)

    results = query.paginate(page=page, per_page=20, error_out=False)
    characters = Character.query.filter_by(is_active=True).order_by(Character.name).all()

    return render_template('search/frames.html', results=results,
                           characters=characters,
                           args=request.args)


@search_bp.route('/rankings')
def rankings():
    page = request.args.get('page', 1, type=int)
    char_id = request.args.get('character_id', type=int)
    tier = request.args.get('tier', '').strip()

    query = PlayerProfile.query
    if char_id:
        query = query.filter_by(character_id=char_id)
    if tier:
        query = query.filter_by(tier=tier)

    results = query.order_by(PlayerProfile.lp.desc()).paginate(
        page=page, per_page=50, error_out=False)

    characters = Character.query.filter_by(is_active=True).order_by(Character.name).all()
    tiers = ['Bronze', 'Silver', 'Gold', 'Platinum', 'Diamond', 'Master', 'Grandmaster']

    selected_char = Character.query.get(char_id) if char_id else None

    return render_template('search/rankings.html', results=results,
                           characters=characters, tiers=tiers,
                           selected_char=selected_char,
                           selected_tier=tier,
                           args=request.args)
