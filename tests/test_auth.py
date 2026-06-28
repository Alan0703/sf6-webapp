from app.models import Account


def test_register_creates_account(client, db):
    resp = client.post('/auth/register', data={
        'name': 'Bob', 'pwd': 'bob123', 'confirm_pwd': 'bob123',
    }, follow_redirects=True)
    assert resp.status_code == 200
    bob = Account.query.filter_by(name='Bob').first()
    assert bob is not None
    assert bob.pwd == 'bob123'        # 明文，依規格書
    assert bob.uid == 'U003'          # 流水號接續 U001/U002
    assert bob.admin == 0


def test_register_duplicate_name_rejected(client, db):
    client.post('/auth/register', data={
        'name': 'Amy', 'pwd': 'whatever', 'confirm_pwd': 'whatever',
    }, follow_redirects=True)
    assert Account.query.filter_by(name='Amy').count() == 1


def test_login_success(client):
    resp = client.post('/auth/login',
                       data={'name': 'Amy', 'pwd': 'amy123'},
                       follow_redirects=True)
    assert resp.status_code == 200
    assert '登出'.encode() in resp.data


def test_login_wrong_password(client):
    resp = client.post('/auth/login',
                       data={'name': 'Amy', 'pwd': 'wrong'},
                       follow_redirects=True)
    assert '錯誤'.encode() in resp.data


def test_logout(user_client):
    resp = user_client.get('/auth/logout', follow_redirects=True)
    assert resp.status_code == 200
