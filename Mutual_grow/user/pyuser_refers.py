from flask_mail import Message
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from flask import Flask, render_template, request, session, redirect, url_for,flash,Blueprint
import datetime
import random
import os
from Mutual_grow.user.forms import RegistrationForm,refer_invite, RequestResetForm, ResetPasswordForm,profile_edit
from Mutual_grow.user.modules import user_login,referrals,redeemcodes,user_message_center,transactions
from Mutual_grow.dashboard.modules import notifications, adm_maintainance
from Mutual_grow import db, bcrypt, app, mail
import json


pyuser_refer = Blueprint('pyuser_refer', __name__)

# user referral function
@pyuser_refer.route("/referrel", methods=['GET', 'POST'])
def referrel():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        form = refer_invite()
        if request.method == 'POST':
            referrel_cod = request.form.get('referrelcode')
            if referrel_cod:
                # finding referral_code owner/person
                user_data = user_login.query.filter_by(referral_code=request.form.get('referrelcode')).first()

                if user_data:  # checking user exits or not
                        # opening referral_code owner/person's referrals table
                        refer = referrals.query.filter_by(user_id=user_data.id).first()
                        # adding + 1 to number of referrals to referral code owner
                        refer.no_refers = refer.no_refers + 1
                        # opening current persons details from user_login
                        temp_sub = user_login.query.filter_by(username=session['temp']).first()
                        # opening current persons referrals details from referrals table
                        temp_refer = referrals.query.filter_by(user_id=temp_sub.id).first()
                        # Adding referral code owners user id (id) in sub1 field
                        temp_refer.sub1 = user_data.id
                        # commit the session
                        db.session.commit()
                        flash("Referral code has been accepted!","success")
                        message = user_message_center(user_id=temp_sub.id, entry='Referral code has been accepted',
                                                 category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                        message1 = user_message_center(user_id=user_data.id, entry=temp_sub.firstname + ' joined under you',
                                                 category='Warning',time=datetime.datetime.now().strftime("%H:%M:%S"))
                        db.session.add(message)
                        db.session.add(message1)
                        db.session.commit()
                        # checking referral_code owner/person's referrals table whether sub1 field is empty or not
                        if refer.sub1:
                            # opening referral_code owner/person's owner(top chain) user_login details
                            refer_data = user_login.query.filter_by(id=refer.sub1).first()
                            # Adding top chains's userid(id) to current users
                            temp_refer.sub2 = refer_data.id
                            # opening top chain(user's) referrals table
                            refer_data_refer = referrals.query.filter_by(user_id=refer_data.id).first()
                            # adding sub_refer + 1 for top chain user
                            refer_data_refer.sub_refers = refer_data_refer.sub_refers + 1
                            message2 = user_message_center(user_id=refer_data.id,
                                                      entry=temp_sub.firstname + ' joined under your friend',
                                                      category='Warning',time=datetime.datetime.now().strftime("%H:%M:%S"))
                            db.session.add(message2)
                            db.session.commit()
                        return redirect('/login')
                else:
                        flash('You Entered a wrong referrel code!', 'danger')

            else:
                flash('Enter a referrel code!', 'warning')
    return render_template('referrel_page.html',skip='/login', title = 'Refer | Mutual grow')


@pyuser_refer.route("/referrel_cycle", methods=['GET', 'POST'])
def referrel_cycle():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                if request.method == 'POST':
                    referrel_cod = request.form.get('referrelcode')
                    if referrel_cod:
                        refer_my_code = user_login.query.filter_by(username=session['user']).first()
                        if referrel_cod != refer_my_code.referral_code:
                            # finding referral_code owner/person
                            user_data = user_login.query.filter_by(referral_code=request.form.get('referrelcode')).first()
                            if user_data:  # checking user exits or not
                                # opening referral_code owner/person's referrals table
                                refer = referrals.query.filter_by(user_id=user_data.id).first()
                                # adding + 1 to number of referrals to referral code owner
                                refer.no_refers = refer.no_refers + 1
                                # opening current persons details from user_login
                                temp_sub = user_login.query.filter_by(username=session['user']).first()
                                # opening current persons referrals details from referrals table
                                temp_refer = referrals.query.filter_by(user_id=temp_sub.id).first()
                                # Adding referral code owners user id (id) in sub1 field
                                temp_refer.sub1 = user_data.id
                                # commit the session
                                db.session.commit()
                                flash("Referral code has been accepted!", "success")
                                message = user_message_center(user_id=temp_sub.id, entry='Referral code has been accepted',
                                                         category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                message1 = user_message_center(user_id=user_data.id,
                                                          entry=temp_sub.firstname + ' joined under you',
                                                          category='Warning',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                db.session.add(message)
                                db.session.add(message1)
                                db.session.commit()
                                reset_pass = user_login.query.filter_by(username=session['user']).first()
                                reset_pass.category = "false"
                                reset_pass.subscription = ''
                                db.session.commit()
                                # checking referral_code owner/person's referrals table whether sub1 field is empty or not
                                if refer.sub1:
                                    # opening referral_code owner/person's owner(top chain) user_login details
                                    refer_data = user_login.query.filter_by(id=refer.sub1).first()
                                    # Adding top chains's userid(id) to current users
                                    temp_refer.sub2 = refer_data.id
                                    # opening top chain(user's) referrals table
                                    refer_data_refer = referrals.query.filter_by(user_id=refer_data.id).first()
                                    # adding sub_refer + 1 for top chain user
                                    refer_data_refer.sub_refers = refer_data_refer.sub_refers + 1
                                    message2 = user_message_center(user_id=refer_data.id,
                                                              entry=temp_sub.firstname + ' joined under your friend',
                                                              category='Warning',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                    db.session.add(message2)
                                    db.session.commit()
                                if 'user' in session:
                                    return redirect('/profile')
                                else:
                                    return redirect('/login')
                            else:
                                flash('You Entered a wrong referrel code!', 'danger')
                        else:
                            flash('Entered your own referral code!',"danger")
                    else:
                        flash('Enter a referrel code!', 'warning')
                return render_template('referrel_page.html',skip='/profile',title='Refers | Mutual Grow')
            else:
                return redirect('/login')
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")
