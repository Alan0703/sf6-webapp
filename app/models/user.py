from flask_login import UserMixin
from app.extensions import db, login_manager


class Account(UserMixin, db.Model):
    """使用者帳號（規格書 Table: Account）。

    密碼以明文儲存（pwd VARCHAR(15)），完全依規格書設計。
    """
    __tablename__ = 'Account'

    uid = db.Column(db.String(4), primary_key=True)          # 使用者 id，PK_Account
    name = db.Column(db.String(12), nullable=False)          # 使用者名稱
    pwd = db.Column(db.String(15), nullable=False)           # 使用者密碼（明文）
    admin = db.Column(db.Integer, nullable=False, default=0) # 0=一般 1=管理者，CK_Account_Admin

    __table_args__ = (
        db.CheckConstraint('admin IN (0,1)', name='CK_Account_Admin'),
    )

    # Flask-Login 以 uid 作為識別碼
    def get_id(self):
        return self.uid

    def check_password(self, password):
        return self.pwd == password

    def is_admin(self):
        return self.admin == 1

    def __repr__(self):
        return f'<Account {self.uid} {self.name}>'


@login_manager.user_loader
def load_user(uid):
    return db.session.get(Account, uid)
