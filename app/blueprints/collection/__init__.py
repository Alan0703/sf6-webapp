from flask import Blueprint

collection_bp = Blueprint('collection', __name__)

from app.blueprints.collection import routes  # noqa
