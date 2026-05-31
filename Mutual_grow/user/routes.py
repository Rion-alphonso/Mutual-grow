from flask_mail import Message
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from flask import Flask, render_template, request, session, redirect, url_for,flash,Blueprint
from datetime import datetime
import datetime
from Mutual_grow import mail,smtp_config
import os
from Mutual_grow.payment.modules import users_mgcoins
from Mutual_grow.user.forms import RegistrationForm,refer_invite, RequestResetForm, ResetPasswordForm,profile_edit
from Mutual_grow.user.modules import user_login,referrals,redeemcodes,user_message_center,transactions
from Mutual_grow.dashboard.modules import notifications, adm_maintainance
from Mutual_grow import db, bcrypt, app, mail
from Mutual_grow.utils.routes import send_mail_flask
import json


user = Blueprint('user', __name__)
with open('Mutual_grow/config.json', 'r') as c:
    params = json.load(c)["params"]
app.config['UPLOAD_FOLDER'] = params['upload_location']

"""
    THIS FUNCTION IS USED TO TAKE THE VALUES FROM THE USER LIKE EMAIL ASWELL PASSWORD AFTER THAT WE WILL CHECK WHETHER USER IN SESSION OR 
    NOT IF YES THEN HE WILL AUTO LOGGED IN ELSE GIVAN VALUES WILL BE CHECKED AND COMPAIRED WITH DATABASE IF DATA IS MATCHED THEN USER WILL 
    BE LOGGED IN WITH SESSION NAME EMAIL GIVAN IF USER DOES NOT HAVE AN ACCOUNT THEN HE CAN CREATE HIS OWN ACCOUNT AND THOSE VALUES WILL 
    BE TAKEN AND ADDS IN THE DATABASE AND USER WILL LOGGED IN.  
"""
@user.route("/signup", methods=['GET', 'POST'])
def signup2():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        form = RegistrationForm()
        if form.validate_on_submit():
            firstname = form.firstname.data
            lastname = form.lastname.data
            email = form.email.data
            username = form.username.data
            phone = form.phonenumber.data
            hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
            #N = 7
            # using random.choices()
            # generating random strings
            #res = ''.join(secrets.choice(string.ascii_uppercase + string.digits) for i in range(N))
            user_reg_data = user_login(firstname=firstname, lastname=lastname, email=email,
                                       phone=phone, username=username, password=hashed_password)
            db.session.add(user_reg_data)
            db.session.commit()
            user_refer_data = user_login.query.filter_by(email=email).first()
            refer_data = referrals(user_id=user_refer_data.id,username=user_refer_data.username)
            db.session.add(refer_data)
            db.session.commit()
            mg = users_mgcoins(user_id=user_refer_data.id)
            db.session.add(mg)
            db.session.commit()
            session['temp'] = username
            user_notfiy = user_login.query.filter_by(username=username).first()
            notify = notifications(name="User login --> "+ username, msg ="The New user has been signed in, To check his details go to user option in dashboard",
                                   link="/adm_user_view/",record=user_notfiy.id)
            db.session.add(notify)
            db.session.commit()
            message = user_message_center(user_id=user_notfiy.id,entry='Registration Successfull',category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
            db.session.add(message)
            db.session.commit()
            smtp_data = smtp_config(smtp=2)
            app.config.update(dict(
                MAIL_SERVER=smtp_data[2],
                MAIL_PORT=smtp_data[3],
                MAIL_USE_TLS=smtp_data[4],
                MAIL_USERNAME=smtp_data[0],
                MAIL_PASSWORD=smtp_data[1],
            ))
            mail.init_app(app)
            send_mail_flask([email], 'Registration Successful', 'mail_sender/html_sen.html', name=firstname)
            return redirect("/referrel")
        else:
            pass

    return render_template('signup2.html', title='Login',form=form)

    
# THIS ROUTE IS USED FOR LOGGING USER IN THE SESSION
@user.route("/login", methods=['GET', 'POST'])
def login():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if request.method == 'POST':
            username = request.form.get("email")
            userpass = request.form.get("password")
            login = user_login.query.filter_by(email=username).first()
            if login and bcrypt.check_password_hash(login.password, userpass):
                session['user'] = login.username
                return redirect('/home')
            else:
                flash('Email id or Password does not exists', 'danger')
                return redirect('/login')
    return render_template('login.html', title='Login')


# THIS FUNCTION IS USED FOR LOGOUT THE USER FROM THE SESSION
@user.route("/logout")
def logout():
    session.pop('user')
    return redirect("/login")



# user profile page
@user.route("/profile", methods=['GET', 'POST'])
def profile():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                refer = referrals.query.filter_by(user_id=user_data.id).first()
                return render_template('profile4.html', title='Profile | R&R Mutual grow', user_data=user_data ,refer=refer)
            else:
                return redirect('/login')
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


# user edit profile -->option/function
@user.route("/edit_profile", methods=['GET', 'POST'])
def edit_profile():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                form = profile_edit()
                user_data = user_login.query.filter_by(username=session['user']).first()
                refer = referrals.query.filter_by(user_id=user_data.id).first()
                if request.method == 'POST':
                        check_username = user_login.query.filter_by(username=request.form.get('username')).first()
                        if check_username:
                            if str(check_username.username) != str(session['user']):
                                flash("Username already exits", "danger")
                                return redirect('/edit_profile')
                            else:
                                f = request.files['file1']
                                if f:
                                    f.save(os.path.join('.\\Mutual_grow\\static\\img',
                                                        f.filename))
                                user_data.firstname = request.form.get('firstname')
                                user_data.lastname = request.form.get('lastname')
                                user_data.username = request.form.get('username')
                                print(session['user'])
                                change_refer = referrals.query.filter_by(username=session['user']).first()
                                change_purchase = user_payments.query.filter_by(username=session['user']).all()

                                change_refer.username = request.form.get('username')
                                if change_purchase:
                                    for change_purchase in change_purchase:
                                        change_purchase.username = request.form.get('username')

                                session['user'] = request.form.get('username')
                                user_data.phone = request.form.get('phone')
                                user_data.dob = request.form.get('dob')
                                user_data.city = request.form.get('city')
                                user_data.country = request.form.get('country')
                                if f.filename:
                                    user_data.image_file = f.filename
                                db.session.commit()
                                session['user'] = request.form.get('username')
                                message = user_message_center(user_id=user_data.id, entry='Profile has been updated',
                                                         category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                db.session.add(message)
                                db.session.commit()
                                flash("Changes has been done", "success")
                                return redirect('/profile')
                        else:
                                f = request.files['file1']
                                if f:
                                    f.save(os.path.join('.\\Mutual_grow\\static\\img',
                                                    f.filename))
                                user_data.firstname = request.form.get('firstname')
                                user_data.lastname = request.form.get('lastname')
                                user_data.username = request.form.get('username')
                                change_refer = referrals.query.filter_by(username=session['user']).first()
                                change_purchase = user_payments.query.filter_by(username=session['user']).all()

                                change_refer.username = request.form.get('username')
                                if change_purchase:
                                    for change_purchase in change_purchase:
                                        change_purchase.username = request.form.get('username')

                                session['user'] = request.form.get('username')
                                user_data.phone = request.form.get('phone')
                                user_data.dob = request.form.get('dob')
                                user_data.city = request.form.get('city')
                                user_data.country = request.form.get('country')
                                if f.filename:
                                    user_data.image_file = f.filename

                                db.session.commit()
                                session['user'] = request.form.get('username')
                                message = user_message_center(user_id=user_data.id, entry='Profile has been updated',
                                                         category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                db.session.add(message)
                                db.session.commit()
                                flash("Changes has been done", "success")
                                return redirect('/profile')

                return render_template('edit_profile.html', title='Profile | R&R Mutual grow', user_data=user_data
                                       , refer=refer, form=form)
            else:
                return redirect('/login')
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")






