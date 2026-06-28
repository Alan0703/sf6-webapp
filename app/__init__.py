import os
import click
import sqlite3
from flask import Flask, render_template
from sqlalchemy import event
from sqlalchemy.engine import Engine

from app.config import config
from app.extensions import db, migrate, login_manager, csrf


# 啟用 SQLite 外鍵約束（讓 FK 的 CASCADE / SET NULL 生效）
@event.listens_for(Engine, 'connect')
def _set_sqlite_pragma(dbapi_conn, connection_record):
    if isinstance(dbapi_conn, sqlite3.Connection):
        cursor = dbapi_conn.cursor()
        cursor.execute('PRAGMA foreign_keys=ON')
        cursor.execute('PRAGMA journal_mode=WAL')
        cursor.close()


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    # 確保 model 都被載入
    from app import models  # noqa: F401

    # 註冊 Blueprints
    from app.blueprints.auth import auth_bp
    from app.blueprints.characters import characters_bp
    from app.blueprints.mychars import mychars_bp
    from app.blueprints.support import support_bp
    from app.blueprints.analytics import analytics_bp
    from app.blueprints.admin import admin_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(characters_bp, url_prefix='/characters')
    app.register_blueprint(mychars_bp, url_prefix='/mychars')
    app.register_blueprint(support_bp, url_prefix='/support')
    app.register_blueprint(analytics_bp, url_prefix='/analytics')
    app.register_blueprint(admin_bp, url_prefix='/admin')

    @app.route('/')
    def index():
        from app.models import Character
        characters = Character.query.order_by(Character.cid).all()
        return render_template('index.html', characters=characters)

    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template('errors/500.html'), 500

    @app.cli.command('seed')
    @click.option('--reset', is_flag=True, help='清空資料表後重新建立並填入資料')
    def seed_command(reset):
        """建立資料表並填入規格書的初始資料。"""
        from seeds.seed_data import seed_all
        if reset:
            click.echo('重建資料表...')
            db.drop_all()
        db.create_all()
        seed_all()
        click.echo('✓ Seed 完成！')

    return app
