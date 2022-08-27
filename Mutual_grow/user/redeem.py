import datetime
import secrets
import string

from flask_mail import Message
from flask import Flask, render_template, request, session, redirect, url_for, flash, Blueprint

from Mutual_grow.payment.modules import users_mgcoins
from Mutual_grow.user.modules import user_login, referrals, redeemcodes, user_message_center, transactions,active_codes
from Mutual_grow import db, bcrypt, app, mail

redeem = Blueprint('redeem', __name__)

# feedback form
@redeem.route("/redeem_link", methods=['GET', 'POST'])
def redeem_active():
    if request.method == 'POST':
        firstname = request.form.get('firstname')
        lastname = request.form.get('lastname')
        email = request.form.get('email')
        phone = request.form.get('phone')
        feedback = request.form.get('feedback')
        entry = redeemcodes.query.first()
        check = active_codes.query.filter_by(email=email).first()
        try:
            check_data = user_login.query.filter_by(email=email).first()
            if check_data.subscription:
                flash('You already have the subscription active','danger')
                return redirect('/redeem_link')
            else:
                if check:
                    flash("Ooops! This Email id is already used.",'danger')

                else:
                    data = active_codes(firstname=firstname,lastname=lastname,email=email,phone=phone,feedback=feedback,redeemcode=entry.redeemcode)
                    db.session.add(data)
                    db.session.commit()
                    #msg_sent(email,firstname,entry)
                    msg = Message('Redeemcode Received',
                                  sender='noreply@demo.com',
                                  recipients=[email])
                    msg.body = f'''Thankyou for Your Feedback! {firstname},
    
    
    For celebrating our launch and complementing our users we are giving Redeemcode, so user can use and take a experience.
    
    redeemcode is given here also the redeem page link is given.
    
    
    step 1: You should create a account
    step 2: visit here (http://192:168.0.109/redeem_link) or (http://192:168.0.109/redeem_link)
    step 3: Enter your credentials and redeemcode there and submit.
    
    
            Redeemcode: {str(entry.redeemcode)}
    
    
    If you have any doubt related to this you can visit contacr-us page.
    
    
    Thanks & Reguards
    
    R&R Mutual grow - group.'''

                    mail.send(msg)
                    db.session.delete(entry)
                    db.session.commit()
                    return redirect('/fd_success')
        except:
            flash("entered Invaild email id",'danger')
            return redirect('/redeem_link')
    return render_template('feedback1.html',title='Feedback Form | Mutual Grow')


@redeem.route("/fd_success",methods=['POST','GET'])
def fd_success():
    return render_template('fd_success.html',title='Feedback Form | Mutual Grow')


# redeemcode redeemer
@redeem.route("/redeemer", methods=['GET', 'POST'])
def redeemer():
    if request.method == 'POST':
        email = request.form.get('email')
        redeem = request.form.get('redeemcode')
        data = active_codes.query.filter_by(email=email).first()
        entry = user_login.query.filter_by(email=email).first()
        try:
            if data.email and redeem == data.redeemcode:
                if data.used == 'yes':
                    flash("This Redeemcode has been redeemed already!",'danger')
                    return redirect('/redeemer')
                else:
                    if entry.subscription:
                        flash('Sorry! You already have the Active Plan.','danger')
                    else:
                        N = 7  # 7 alpha-charachter long referral code
                        # it will give us a random 7 char long referral code
                        res = ''.join(secrets.choice(string.ascii_uppercase + string.digits) for i in range(N))
                        entry.subscription = 'beginner'
                        entry.referral_code = res
                        data.used = 'Yes'
                        mg_data = users_mgcoins.query.filter_by(user_id=data.user_id).first()
                        mg_data.limit = int(mg_data.limit) + 10
                        msg = user_message_center(user_id=entry.id,entry='Redeemcode Successful',category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                        msg1 = user_message_center(user_id=entry.id, entry='Subscription Activated', category='success',
                                                  time=datetime.datetime.now().strftime("%H:%M:%S"))
                        db.session.add(msg)
                        db.session.add(msg1)
                        db.session.commit()
                        return redirect('/redeem_success')
            else:
                flash('Sorry! You have entered incorrect email and redeemcode.', 'danger')
        except:
            flash("Email id or Redeemcode doesn't matches!", 'danger')
            return redirect('/redeemer')
    return render_template('redeemer.html')

#success page
@redeem.route("/redeem_success", methods=['GET', 'POST'])
def redeem_success():
    return render_template('rd_success.html')

# sending redeemcode though mail
def msg_sent(firstname,email,entry):
    msg = Message('Redeemcode Received',
                  sender='noreply@demo.com',
                  recipients=[email])
    msg.body = f'''Thankyou for Your Feedback! {firstname},


For celebrating our launch and complementing our users we are giving Redeemcode, so user can use and take a experience.

redeemcode is given here also the redeem page link is given.


step 1: You should create a account
step 2: visit here (http://192:168.0.109/redeem_link) or (http://192:168.0.109/redeem_link)
step 3: Enter your credentials and redeemcode there and submit.


        Redeemcode: {str(entry.redeemcode)}


If you have any doubt related to this you can visit contacr-us page.


Thanks & Reguards

R&R Mutual grow - group.'''


    mail.send(msg)