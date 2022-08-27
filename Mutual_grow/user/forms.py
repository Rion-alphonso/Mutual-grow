from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from Mutual_grow.user.modules import user_login


class RegistrationForm(FlaskForm):
    firstname = StringField('firstname',
                            validators={DataRequired(), Length(min=3, max=25)})
    lastname = StringField('lastname',
                           validators=[DataRequired(), Length(min=3, max=25)])
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    phonenumber = StringField('Phonenumber',
                              validators=[DataRequired(), Length(min=10, max=13)])
    username = StringField('Username',
                          validators=[DataRequired(), Length(min=3, max=20)])
    #referrel = StringField('Referrel',
                       #validators=[DataRequired(), Length(min=7, max=7)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Sign Up')

    def validate_email(self, email):
        user = user_login.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('That email is already exits!.')

    def validate_username(self, username):
        user = user_login.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('That Username is already exits!.')



class LoginForm(FlaskForm):
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

    def validate_email(self, email):
        user = user_login.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('That email is taken. Please choose a different one.')


class profile_edit(FlaskForm):
    firstname = StringField('firstname',
                            validators=[DataRequired(), Length(min=2, max=25)])
    lastname = StringField('lastname',
                           validators=[DataRequired(), Length(min=2, max=25)])
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    phonenumber = StringField('Phonenumber',
                              validators=[DataRequired(), Length(min=10, max=13)])
    username = StringField('Username',
                          validators=[DataRequired(), Length(min=3, max=20)])
    #referrel = StringField('Referrel',
                       #validators=[DataRequired(), Length(min=7, max=7)])
    bithday = PasswordField('Birthday',
                            validators=[DataRequired()])
    city = PasswordField('City',
                         validators=[DataRequired(), Length(min=3, max=25)])
    country = PasswordField('Country',
                            validators=[DataRequired(), Length(min=3, max=25)])
    submit = SubmitField('Save changes')


    def validate_username(self, username):
        user = user_login.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('That Username is already taken.')




class RequestResetForm(FlaskForm):
    email = StringField('Email',
                        validators=[DataRequired(), Email()])
    submit = SubmitField('Request Password Reset')

    def validate_email(self, email):
        user = user_login.query.filter_by(email=email.data).first()
        if user is None:
            raise ValidationError('There is no account with that email. You must register first.')

class refer_invite(FlaskForm):
    referral_code = StringField('Referral Code',
                        validators=[DataRequired(), Length(7)])
    submit = SubmitField('Continue')

    def validate_referral_code(self, referral_code):
        user = user_login.query.filter_by(referral_code=referral_code.data).first()
        if user is None:
            raise ValidationError('Invalid Referral code.')

class ResetPasswordForm(FlaskForm):
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password',
                                     validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Reset Password')
