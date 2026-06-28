from flask import render_template, redirect, url_for, flash, request, abort
from flask_login import current_user
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, NumberRange
from app.blueprints.admin import admin_bp
from app.models import Account, Character, Skill, Form, UsingCharacter
from app.extensions import db
from app.utils import next_id


@admin_bp.before_request
def require_admin():
    if not current_user.is_authenticated or not current_user.is_admin():
        abort(403)


# ─── Forms ────────────────────────────────────────────
class CharacterForm(FlaskForm):
    cid = StringField('角色 id（留空自動產生）', validators=[Optional(), Length(1, 2)])
    name = StringField('角色名稱', validators=[DataRequired(), Length(1, 12)])
    icon = StringField('頭像路徑', validators=[Optional(), Length(max=50)])
    submit = SubmitField('儲存')


class SkillForm(FlaskForm):
    cid = SelectField('角色', validators=[DataRequired()])
    name = StringField('招式名稱', validators=[DataRequired(), Length(1, 20)])
    atk = IntegerField('攻擊力', validators=[Optional(), NumberRange(min=0)])
    type = SelectField('類型', choices=[('A', 'A'), ('B', 'B'), ('C', 'C')])
    submit = SubmitField('新增招式')


# ─── Dashboard ────────────────────────────────────────
@admin_bp.route('/')
def dashboard():
    stats = {
        'accounts': Account.query.count(),
        'characters': Character.query.count(),
        'skills': Skill.query.count(),
        'scores': UsingCharacter.query.count(),
        'forms': Form.query.count(),
    }
    return render_template('admin/dashboard.html', stats=stats)


# ─── 帳號管理 ─────────────────────────────────────────
@admin_bp.route('/accounts')
def accounts():
    accounts = Account.query.order_by(Account.uid).all()
    return render_template('admin/accounts.html', accounts=accounts)


@admin_bp.route('/accounts/<uid>/toggle-admin', methods=['POST'])
def toggle_admin(uid):
    account = Account.query.get_or_404(uid)
    if account.uid == current_user.uid:
        flash('無法變更自己的管理權限。', 'warning')
    else:
        account.admin = 0 if account.admin == 1 else 1
        db.session.commit()
        flash(f'{account.name} 的管理權限已更新。', 'success')
    return redirect(url_for('admin.accounts'))


# ─── 角色管理 ─────────────────────────────────────────
@admin_bp.route('/characters', methods=['GET', 'POST'])
def characters():
    form = CharacterForm()
    if form.validate_on_submit():
        cid = (form.cid.data or '').strip()
        if not cid:
            cid = next_id([c.cid for c in Character.query.all()], 'C', 1)
        if Character.query.get(cid):
            flash(f'角色 id {cid} 已存在。', 'danger')
        else:
            db.session.add(Character(cid=cid, name=form.name.data, icon=form.icon.data))
            db.session.commit()
            flash(f'角色 {form.name.data} 已新增。', 'success')
            return redirect(url_for('admin.characters'))

    characters = Character.query.order_by(Character.cid).all()
    return render_template('admin/characters.html', characters=characters, form=form)


@admin_bp.route('/characters/<cid>/edit', methods=['GET', 'POST'])
def edit_character(cid):
    char = Character.query.get_or_404(cid)
    form = CharacterForm(obj=char)
    if form.validate_on_submit():
        char.name = form.name.data
        char.icon = form.icon.data
        db.session.commit()
        flash(f'角色 {char.name} 已更新。', 'success')
        return redirect(url_for('admin.characters'))
    return render_template('admin/edit_character.html', char=char, form=form)


@admin_bp.route('/characters/<cid>/delete', methods=['POST'])
def delete_character(cid):
    char = Character.query.get_or_404(cid)
    db.session.delete(char)
    db.session.commit()
    flash(f'角色 {char.name} 已刪除。', 'success')
    return redirect(url_for('admin.characters'))


# ─── 招式管理 ─────────────────────────────────────────
@admin_bp.route('/skills', methods=['GET', 'POST'])
def skills():
    form = SkillForm()
    form.cid.choices = [(c.cid, f'{c.cid} - {c.name}')
                        for c in Character.query.order_by(Character.cid).all()]
    if form.validate_on_submit():
        sid = next_id([s.sid for s in Skill.query.all()], 'S', 2)
        db.session.add(Skill(sid=sid, cid=form.cid.data, name=form.name.data,
                             atk=form.atk.data or 0, type=form.type.data))
        db.session.commit()
        flash(f'招式 {sid} 已新增。', 'success')
        return redirect(url_for('admin.skills'))

    skills = db.session.query(Skill, Character)\
        .join(Character, Skill.cid == Character.cid)\
        .order_by(Skill.cid, Skill.sid).all()
    return render_template('admin/skills.html', skills=skills, form=form)


@admin_bp.route('/skills/<sid>/<cid>/delete', methods=['POST'])
def delete_skill(sid, cid):
    skill = Skill.query.filter_by(sid=sid, cid=cid).first_or_404()
    db.session.delete(skill)
    db.session.commit()
    flash(f'招式 {sid} 已刪除。', 'success')
    return redirect(url_for('admin.skills'))


# ─── 使用者收藏角色分數 ───────────────────────────────
@admin_bp.route('/scores')
def scores():
    rows = db.session.query(UsingCharacter, Account, Character)\
        .join(Account, UsingCharacter.uid == Account.uid)\
        .join(Character, UsingCharacter.cid == Character.cid)\
        .order_by(UsingCharacter.uid, UsingCharacter.score.desc()).all()
    return render_template('admin/scores.html', rows=rows)


@admin_bp.route('/scores/<uid>/<cid>/update', methods=['POST'])
def update_score(uid, cid):
    uc = UsingCharacter.query.filter_by(uid=uid, cid=cid).first_or_404()
    uc.score = request.form.get('score', uc.score, type=int)
    db.session.commit()
    flash(f'已更新 {uid} 的 {cid} 分數為 {uc.score}。', 'success')
    return redirect(url_for('admin.scores'))


@admin_bp.route('/scores/<uid>/<cid>/delete', methods=['POST'])
def delete_score(uid, cid):
    uc = UsingCharacter.query.filter_by(uid=uid, cid=cid).first_or_404()
    db.session.delete(uc)
    db.session.commit()
    flash(f'已移除 {uid} 的收藏角色 {cid}。', 'success')
    return redirect(url_for('admin.scores'))


# ─── 客服表單 ─────────────────────────────────────────
@admin_bp.route('/forms')
def forms():
    forms = Form.query.order_by(Form.fid.desc()).all()
    return render_template('admin/forms.html', forms=forms)
