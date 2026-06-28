"""客服表單 (Form) 與管理後台測試。"""
from app.models import Form, Skill, Character


def test_submit_form(user_client, db):
    resp = user_client.post('/support/', data={'text': '我的角色不見了'},
                            follow_redirects=True)
    assert resp.status_code == 200
    f = Form.query.filter_by(uid='U002').first()
    assert f is not None
    assert f.text == '我的角色不見了'
    assert f.fid == 'F001'


def test_support_requires_login(client):
    resp = client.get('/support/', follow_redirects=False)
    assert resp.status_code in (302, 401)


def test_admin_dashboard_requires_admin(user_client):
    resp = user_client.get('/admin/')
    assert resp.status_code == 403


def test_admin_dashboard_ok(admin_client):
    resp = admin_client.get('/admin/')
    assert resp.status_code == 200


def test_admin_add_character(admin_client, db):
    resp = admin_client.post('/admin/characters',
                             data={'cid': '', 'name': 'Ninja', 'icon': ''},
                             follow_redirects=True)
    assert resp.status_code == 200
    assert Character.query.filter_by(name='Ninja').first() is not None


def test_admin_add_skill(admin_client, db):
    resp = admin_client.post('/admin/skills',
                             data={'cid': 'C1', 'name': '迴旋踢', 'atk': '50', 'type': 'B'},
                             follow_redirects=True)
    assert resp.status_code == 200
    skill = Skill.query.filter_by(cid='C1', atk=50).first()
    assert skill is not None
    assert skill.name == '迴旋踢'


def test_delete_character_cascades_skills(admin_client, db):
    admin_client.post('/admin/characters/C1/delete', follow_redirects=True)
    assert Character.query.get('C1') is None
    assert Skill.query.filter_by(cid='C1').count() == 0
