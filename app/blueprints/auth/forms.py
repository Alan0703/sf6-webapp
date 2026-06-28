from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from app.models import Account


class RegistrationForm(FlaskForm):
    name = StringField('使用者名稱', validators=[DataRequired(), Length(1, 12)])
    pwd = PasswordField('密碼', validators=[DataRequired(), Length(1, 15)])
    confirm_pwd = PasswordField('確認密碼',
                                validators=[DataRequired(),
                                            EqualTo('pwd', message='兩次密碼不一致')])
    submit = SubmitField('立即註冊')

    def validate_name(self, field):
        if Account.query.filter_by(name=field.data).first():
            raise ValidationError('此使用者名稱已被使用')


class LoginForm(FlaskForm):
    name = StringField('使用者名稱', validators=[DataRequired(), Length(1, 12)])
    pwd = PasswordField('密碼', validators=[DataRequired(), Length(1, 15)])
    remember_me = BooleanField('保持登入')
    submit = SubmitField('登入')
