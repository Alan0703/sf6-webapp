import pytest
from app import create_app
from app.extensions import db as _db
from app.models import Account, Character, Skill, UsingCharacter


@pytest.fixture(scope='function')
def app():
    app = create_app('testing')
    with app.app_context():
        _db.create_all()
        _seed(_db)
        yield app
        _db.session.remove()
        _db.drop_all()


def _seed(db):
    admin = Account(uid='U001', name='Alan', pwd='alan123', admin=1)
    user = Account(uid='U002', name='Amy', pwd='amy123', admin=0)
    db.session.add_all([admin, user])
    c1 = Character(cid='C1', name='Warrior', icon='icon/warrior.png')
    c2 = Character(cid='C2', name='Mage', icon='icon/mage.png')
    db.session.add_all([c1, c2])
    db.session.add(Skill(sid='S01', cid='C1', name='斬擊', atk=100, type='A'))
    db.session.add(UsingCharacter(uid='U002', cid='C2', score=850))
    db.session.commit()


@pytest.fixture(scope='function')
def db(app):
    with app.app_context():
        yield _db


@pytest.fixture(scope='function')
def client(app):
    return app.test_client()


def _login(client, name, pwd):
    return client.post('/auth/login',
                       data={'name': name, 'pwd': pwd},
                       follow_redirects=True)


@pytest.fixture(scope='function')
def user_client(app):
    client = app.test_client()
    _login(client, 'Amy', 'amy123')
    return client


@pytest.fixture(scope='function')
def admin_client(app):
    client = app.test_client()
    _login(client, 'Alan', 'alan123')
    return client
