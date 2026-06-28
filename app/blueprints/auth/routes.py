from flask import render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.blueprints.auth import auth_bp
from app.blueprints.auth.forms import RegistrationForm, LoginForm
from app.models import Account
from app.extensions import db
from app.utils import next_id


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    form = RegistrationForm()
    if form.validate_on_submit():
        uids = [a.uid for a in Account.query.all()]
        account = Account(
            uid=next_id(uids, 'U', 3),
            name=form.name.data,
            pwd=form.pwd.data,   # 明文，依規格書
            admin=0,
        )
        db.session.add(account)
        db.session.commit()
        flash('註冊成功！請登入。', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html', form=form)


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    form = LoginForm()
    if form.validate_on_submit():
        account = Account.query.filter_by(name=form.name.data).first()
        if account is None or not account.check_password(form.pwd.data):
            flash('使用者名稱或密碼錯誤', 'danger')
            return render_template('auth/login.html', form=form)

        login_user(account, remember=form.remember_me.data)
        next_page = request.args.get('next')
        return redirect(next_page or url_for('index'))

    return render_template('auth/login.html', form=form)


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('已成功登出。', 'info')
    return redirect(url_for('index'))
