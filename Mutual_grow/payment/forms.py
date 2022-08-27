from flask_wtf import FlaskForm
from flask import session
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from Mutual_grow.user.modules import user_login

class payment_confirm_Form(FlaskForm):
    order_id = StringField('Order_id', validators=[DataRequired(),Length(min=18, max=20)])
    submit = SubmitField('Proceed')

class withdraw_form(FlaskForm):
    amount = StringField('Amount', validators=[DataRequired(),Length(min=1, max=4)])
    phone = StringField('Phone', validators=[DataRequired(), Length(min=10, max=13)])
    upi = StringField('Upi_Id', validators=[DataRequired(), Length(min=7, max=25)])
    submit = SubmitField('Withdraw')

    def validate_anount(self, amount):
        user = user_login.query.filter_by(username=session['user']).first()
        bal = user.balance
        if  (bal - amount) < 0 :
            raise ValidationError('Insufficient balance in your Wallet.')



