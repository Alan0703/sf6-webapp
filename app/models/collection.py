from app.extensions import db


class UsingCharacter(db.Model):
    """使用者持有 / 使用的角色與分數（規格書 Table: UsingCharacter）。"""
    __tablename__ = 'UsingCharacter'

    uid = db.Column(                                  # 使用者 id，PK + FK_UsingCharacter_Account
        db.String(4),
        db.ForeignKey('Account.uid', ondelete='CASCADE', onupdate='CASCADE'),
        primary_key=True,
    )
    cid = db.Column(                                  # 角色 id，PK + FK_UsingCharacter_Character
        db.String(2),
        db.ForeignKey('Character.cid', ondelete='CASCADE', onupdate='CASCADE'),
        primary_key=True,
    )
    score = db.Column(db.Integer, nullable=False, default=0)  # 使用角色分數

    account = db.relationship('Account', backref=db.backref(
        'using_characters', lazy='dynamic',
        cascade='all, delete-orphan', passive_deletes=True))

    def __repr__(self):
        return f'<UsingCharacter uid={self.uid} cid={self.cid} score={self.score}>'

    def to_dict(self):
        return {'uid': self.uid, 'cid': self.cid, 'score': self.score}
