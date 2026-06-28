from app.extensions import db


class Character(db.Model):
    """角色（規格書 Table: Character）。"""
    __tablename__ = 'Character'

    cid = db.Column(db.String(2), primary_key=True)   # 角色 id，PK_Character
    name = db.Column(db.String(12), nullable=False)   # 角色名稱
    icon = db.Column(db.String(50))                   # 使用者頭像（路徑）

    skills = db.relationship(
        'Skill', backref='character', lazy='dynamic',
        cascade='all, delete-orphan', passive_deletes=True,
    )
    users = db.relationship(
        'UsingCharacter', backref='character', lazy='dynamic',
        cascade='all, delete-orphan', passive_deletes=True,
    )

    def __repr__(self):
        return f'<Character {self.cid} {self.name}>'

    def to_dict(self):
        return {'cid': self.cid, 'name': self.name, 'icon': self.icon}


class Skill(db.Model):
    """招式 / 技能（規格書 Table: Skill）。"""
    __tablename__ = 'Skill'

    sid = db.Column(db.String(3), primary_key=True)   # 技能 id，PK_Skill
    cid = db.Column(                                  # 角色 id，PK_Skill + FK_Skill_Character
        db.String(2),
        db.ForeignKey('Character.cid', ondelete='CASCADE', onupdate='CASCADE'),
        primary_key=True,
    )
    name = db.Column(db.String(20), nullable=False, default='')  # 招式名稱
    atk = db.Column(db.Integer, nullable=False, default=0)   # 招式攻擊力
    type = db.Column(db.String(1), nullable=False)          # 招式類型 A/B/C

    __table_args__ = (
        db.CheckConstraint("type IN ('A','B','C')", name='CK_Skill_Type'),
    )

    def __repr__(self):
        return f'<Skill {self.sid} cid={self.cid}>'

    def to_dict(self):
        return {'sid': self.sid, 'cid': self.cid, 'name': self.name,
                'atk': self.atk, 'type': self.type}
