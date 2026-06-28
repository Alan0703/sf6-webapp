from flask import render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, Optional
from app.blueprints.members import members_bp
from app.models.player import PlayerProfile
from app.extensions import db


class SettingsForm(FlaskForm):
    username = StringField('使用者名稱', validators=[DataRequired(), Length(3, 64)])
    new_password = PasswordField('新密碼（留空則不修改）', validators=[Optional(), Length(8, 128)])
    confirm_password = PasswordField('確認新密碼', validators=[EqualTo('new_password', message='兩次密碼不一致')])
    submit = SubmitField('儲存設定')


@members_bp.route('/profile')
@login_required
def profile():
    player_profiles = PlayerProfile.query.filter_by(user_id=current_user.id)\
        .order_by(PlayerProfile.lp.desc()).all()
    return render_template('members/profile.html', player_profiles=player_profiles)


@members_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    form = SettingsForm(obj=current_user)
    if form.validate_on_submit():
        current_user.username = form.username.data
        if form.new_password.data:
            current_user.set_password(form.new_password.data)
        db.session.commit()
        flash('設定已儲存。', 'success')
        return redirect(url_for('members.profile'))
    return render_template('members/settings.html', form=form)
