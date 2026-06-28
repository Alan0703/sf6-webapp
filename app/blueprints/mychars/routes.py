from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.blueprints.mychars import mychars_bp
from app.models import Character, UsingCharacter
from app.extensions import db


@mychars_bp.route('/')
@login_required
def index():
    rows = db.session.query(UsingCharacter, Character)\
        .join(Character, UsingCharacter.cid == Character.cid)\
        .filter(UsingCharacter.uid == current_user.uid)\
        .order_by(UsingCharacter.score.desc()).all()
    return render_template('mychars/index.html', rows=rows)


@mychars_bp.route('/add', methods=['POST'])
@login_required
def add():
    cid = request.form.get('cid')
    char = Character.query.get(cid)
    if not char:
        flash('找不到該角色。', 'danger')
        return redirect(url_for('characters.index'))

    existing = UsingCharacter.query.filter_by(uid=current_user.uid, cid=cid).first()
    if existing:
        flash(f'{char.name} 已在你的角色清單中。', 'info')
    else:
        score = request.form.get('score', 0, type=int)
        db.session.add(UsingCharacter(uid=current_user.uid, cid=cid, score=score))
        db.session.commit()
        flash(f'已將 {char.name} 加入你的角色清單。', 'success')
    return redirect(request.referrer or url_for('mychars.index'))


@mychars_bp.route('/<cid>/score', methods=['POST'])
@login_required
def update_score(cid):
    uc = UsingCharacter.query.filter_by(uid=current_user.uid, cid=cid).first_or_404()
    uc.score = request.form.get('score', uc.score, type=int)
    db.session.commit()
    flash('分數已更新。', 'success')
    return redirect(url_for('mychars.index'))


@mychars_bp.route('/<cid>/remove', methods=['POST'])
@login_required
def remove(cid):
    uc = UsingCharacter.query.filter_by(uid=current_user.uid, cid=cid).first()
    if uc:
        db.session.delete(uc)
        db.session.commit()
        flash('已從你的角色清單移除。', 'success')
    return redirect(request.referrer or url_for('mychars.index'))
