from flask import Blueprint

characters_bp = Blueprint('characters', __name__)

from app.blueprints.characters import routes  # noqa
