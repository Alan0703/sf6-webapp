"""填入規格書的初始資料（5 表架構）。

可重複執行：已存在的主鍵不會重複插入。
"""
from app.extensions import db
from app.models import Account, Character, Skill, UsingCharacter, Form

ACCOUNTS = [
    ('U001', 'Alan', 'alan123', 1),
    ('U002', 'Amy', 'amy123', 0),
]

CHARACTERS = [
    ('C1', 'Warrior', 'icon/warrior.png'),
    ('C2', 'Mage', 'icon/mage.png'),
    ('C3', 'Archer', 'icon/archer.png'),
    ('C4', 'Knight', 'icon/knight.png'),
    ('C5', 'Healer', 'icon/healer.png'),
]

USING_CHARACTERS = [
    ('U001', 'C1', 1200),
    ('U002', 'C2', 850),
]

SKILLS = [
    ('S01', 'C1', '斬擊', 100, 'A'),
    ('S02', 'C1', '盾擊', 150, 'B'),
    ('S03', 'C2', '火球術', 200, 'C'),
    ('S04', 'C3', '速射', 120, 'A'),
    ('S05', 'C4', '聖光斬', 180, 'B'),
]

FORMS = [
    ('F001', '角色技能無法正常使用，請協助處理。', 'U001'),
    ('F002', '登入後看不到角色資料。', 'U002'),
]


def seed_all():
    for uid, name, pwd, admin in ACCOUNTS:
        if not db.session.get(Account, uid):
            db.session.add(Account(uid=uid, name=name, pwd=pwd, admin=admin))

    for cid, name, icon in CHARACTERS:
        if not db.session.get(Character, cid):
            db.session.add(Character(cid=cid, name=name, icon=icon))
    db.session.commit()

    for sid, cid, name, atk, type_ in SKILLS:
        if not db.session.get(Skill, (sid, cid)):
            db.session.add(Skill(sid=sid, cid=cid, name=name, atk=atk, type=type_))

    for uid, cid, score in USING_CHARACTERS:
        if not db.session.get(UsingCharacter, (uid, cid)):
            db.session.add(UsingCharacter(uid=uid, cid=cid, score=score))

    for fid, text, uid in FORMS:
        if not db.session.get(Form, fid):
            db.session.add(Form(fid=fid, text=text, uid=uid))

    db.session.commit()
