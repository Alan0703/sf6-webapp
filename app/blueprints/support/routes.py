from flask import render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app.blueprints.support import support_bp
from app.blueprints.support.forms import FormForm
from app.models import Form
from app.extensions import db
from app.utils import next_id


@support_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    form = FormForm()
    if form.validate_on_submit():
        fids = [f.fid for f in Form.query.all()]
        ticket = Form(
            fid=next_id(fids, 'F', 3),
            text=form.text.data,
            uid=current_user.uid,
        )
        db.session.add(ticket)
        db.session.commit()
        flash('客服表單已送出，我們將盡快處理。', 'success')
        return redirect(url_for('support.index'))

    my_forms = Form.query.filter_by(uid=current_user.uid)\
        .order_by(Form.fid.desc()).all()
    return render_template('support/index.html', form=form, my_forms=my_forms)
