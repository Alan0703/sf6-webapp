from flask import Blueprint

mychars_bp = Blueprint('mychars', __name__)

from app.blueprints.mychars import routes  # noqa
