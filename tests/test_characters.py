def test_character_list(client):
    resp = client.get('/characters/')
    assert resp.status_code == 200
    assert 'Warrior'.encode() in resp.data


def test_character_detail_shows_skills(client):
    resp = client.get('/characters/C1')
    assert resp.status_code == 200
    # 招式名稱應顯示，但招式 id（sid）不應出現在前台
    assert '斬擊'.encode() in resp.data
    assert 'S01'.encode() not in resp.data


def test_character_detail_404(client):
    resp = client.get('/characters/ZZ')
    assert resp.status_code == 404


def test_index_lists_characters(client):
    resp = client.get('/')
    assert resp.status_code == 200
    assert 'Warrior'.encode() in resp.data
