from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length


class FormForm(FlaskForm):
    text = TextAreaField('客服內容', validators=[DataRequired(), Length(1, 10000)])
    submit = SubmitField('送出表單')
