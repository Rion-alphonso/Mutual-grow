from flask_mail import Message
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from flask import Flask, render_template, request, session, redirect, url_for, flash, Blueprint
import random
import datetime
from Mutual_grow.dashboard.modules import adm_maintainance
from Mutual_grow.user.modules import user_login, referrals, redeemcodes, user_message_center, transactions
from Mutual_grow import db, bcrypt, app, mail

reset = Blueprint('reset', __name__)

# sending otp to user email --> function
def send_reset_email(user):
    otp = random.randint(0000, 9999)
    print(user)
    try:
        if session['otp']:
            session.pop('otp')
        else:
            session['otp'] = otp
    except:
        if user:
            session['otp'] = otp
            send_mail_reset([user.email], 'Password Reset Request', 'mail_sender/forgotpassword.html',
                      otp=otp)
        '''msg = Message('Password Reset Request',
                      sender='noreply@demo.com',
                      recipients=[user.email])
        #msg.body = fTo reset your password, Enter this four digit One-time-password:
    {str(otp)}

    If you did not make this request then simply ignore this email and no changes will be made.
    
        mail.send(msg)'''
    else:
        flash('User does not Exists.','danger')
        return redirect('/reset_password')

def send_mail_reset(to,subject,template,**kwargs):
    msg = Message(subject=subject,sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template(template, **kwargs)
    mail.send(msg)


# password reset page --> option
@reset.route("/reset_password", methods=['GET', 'POST'])
def reset_request():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if ('user' in session):
            return redirect(url_for('home'))

        if request.method == "POST":
            user = user_login.query.filter_by(email=request.form.get("email")).first()
            if user:
                session["mail"] = request.form.get("email")
                send_reset_email(user)
                flash('An email has been sent with instructions to reset your password.', 'info')
                return redirect(url_for('reset.reset_token'))
            else:
                flash('User does not Exists.', 'danger')
                return redirect('/reset_password')
    return render_template('request-reset-password.html', title='Reset Password')


# checking otp function
@reset.route("/reset_password/otp", methods=['GET', 'POST'])
def reset_token():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if ('user' in session):
            return redirect("/home")

        if request.method == "POST":
            otp = request.form.get("otp")
            print(otp)
            if str(otp) == str(session['otp']):
                flash('OTP has been accepted', 'success')
                return redirect("/reset_password/newpassword")
            else:
                flash('Entered a invalid OTP', 'danger')
    return render_template('resetpassword_otp.html', title='Reset Password')


def validate_referral_code(self, referral_code):
    user = user_login.query.filter_by(referral_code=referral_code.data).first()
    if user is None:
        raise ValidationError('Invalid Referral code.')


# setting-up user new-password --> function
@reset.route("/reset_password/newpassword", methods=['GET', 'POST'])
def reset_pass():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if ('user' in session):
            return redirect("/home")
        try:
            if session['otp']:
                session.pop('otp')

            user_data = user_login.query.filter_by(email=session['mail']).first()
            if request.method == "POST":

                hashed_password = bcrypt.generate_password_hash(request.form.get("password")).decode('utf-8')
                user_data.password = hashed_password
                db.session.commit()
                message = user_message_center(user_id=user_data.id, entry='Password has been changed', category='success',
                                              time=datetime.datetime.now().strftime("%H:%M:%S"))
                db.session.add(message)
                db.session.commit()
                try:
                    session.pop('mail')
                except:
                    flash('Your password has been updated! You are now able to log in', 'success')
                    return redirect("/login")
                flash('Your password has been updated! You are now able to log in', 'success')
                return redirect("/login")
            return render_template('dashboard/reset-password.html', title='Reset Password')

        except:
            user_data = user_login.query.filter_by(email=session["mail"]).first()
            if request.method == "POST":
                hashed_password = bcrypt.generate_password_hash(request.form.get("password")).decode('utf-8')
                user_data.password = hashed_password
                db.session.commit()
                message = user_message_center(user_id=user_data.id, entry='Password has been changed', category='success',
                                              time=datetime.datetime.now().strftime("%H:%M:%S"))
                db.session.add(message)
                db.session.commit()
                try:
                    session.pop('mail')
                except:
                    flash('Your password has been updated! You are now able to log in', 'success')
                    return redirect("/login")
                flash('Your password has been updated! You are now able to log in', 'success')
                return redirect("/login")
            return render_template('dashboard/reset-password.html', title='Reset Password')



