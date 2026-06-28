from app.extensions import db


class Form(db.Model):
    """客服表單（規格書 Table: Form）。"""
    __tablename__ = 'Form'

    fid = db.Column(db.String(4), primary_key=True)         # 客服 id，PK_Form
    text = db.Column(db.String(10000))                      # 客服內容
    uid = db.Column(                                        # 提出者 id，FK_Form_Account（SET NULL）
        db.String(4),
        db.ForeignKey('Account.uid', ondelete='SET NULL', onupdate='SET NULL'),
        nullable=True,
    )

    account = db.relationship('Account', backref=db.backref('forms', lazy='dynamic'))

    def __repr__(self):
        return f'<Form {self.fid} uid={self.uid}>'

    def to_dict(self):
        return {'fid': self.fid, 'text': self.text, 'uid': self.uid}
