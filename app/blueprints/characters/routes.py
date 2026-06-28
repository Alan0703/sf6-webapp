from flask import render_template
from flask_login import current_user
from app.blueprints.characters import characters_bp
from app.models import Character, Skill, UsingCharacter


@characters_bp.route('/')
def index():
    characters = Character.query.order_by(Character.cid).all()
    return render_template('characters/index.html', characters=characters)


@characters_bp.route('/<cid>')
def detail(cid):
    char = Character.query.get_or_404(cid)
    skills = Skill.query.filter_by(cid=cid).order_by(Skill.sid).all()

    owned = False
    if current_user.is_authenticated:
        owned = UsingCharacter.query.filter_by(
            uid=current_user.uid, cid=cid).first() is not None

    return render_template('characters/detail.html',
                           char=char, skills=skills, owned=owned)
