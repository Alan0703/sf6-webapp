from app.models import UsingCharacter


def test_add_to_my_characters(user_client, db):
    resp = user_client.post('/mychars/add', data={'cid': 'C1'},
                            follow_redirects=True)
    assert resp.status_code == 200
    uc = UsingCharacter.query.filter_by(uid='U002', cid='C1').first()
    assert uc is not None
    assert uc.score == 0


def test_update_score(user_client, db):
    resp = user_client.post('/mychars/C2/score', data={'score': '999'},
                            follow_redirects=True)
    assert resp.status_code == 200
    uc = UsingCharacter.query.filter_by(uid='U002', cid='C2').first()
    assert uc.score == 999


def test_remove_from_my_characters(user_client, db):
    user_client.post('/mychars/C2/remove', follow_redirects=True)
    assert UsingCharacter.query.filter_by(uid='U002', cid='C2').first() is None


def test_mychars_requires_login(client):
    resp = client.get('/mychars/', follow_redirects=False)
    assert resp.status_code in (302, 401)


def test_analytics_requires_login(client):
    resp = client.get('/analytics/', follow_redirects=False)
    assert resp.status_code in (302, 401)


def test_analytics_dashboard_ok(user_client):
    resp = user_client.get('/analytics/')
    assert resp.status_code == 200
    assert '角色熱門度'.encode() in resp.data
    assert '玩家排行榜'.encode() in resp.data
