import secrets
import string
from flask import render_template, request, session, redirect, url_for,flash,Blueprint
from datetime import datetime
from flask_mail import Message
from Mutual_grow.utils.modules import Contact,feedback
from Mutual_grow.user.modules import user_login,redeemcodes,active_codes
from Mutual_grow.dashboard.modules import notifications, adm_maintainance
from Mutual_grow import db, mail, params, smtp_config, app

utils = Blueprint('utils', __name__)

# MAIN FILE FOR COLLECTING THE DATA FROM THE USER AND SENDING THE DATA TO RECIPIENTS EMAIL ID
@utils.route("/contact", methods=['GET', 'POST'])
def contact():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:

            if 'user' in session:
                if (request.method == 'POST'):
                    name = request.form.get('name')
                    email = request.form.get('email')
                    phone = request.form.get('phone')
                    subject = request.form.get('sub')
                    message = request.form.get('msg')
                    user = user_login.query.filter_by(username=session['user']).first()
                    entry = Contact(name=name, phone=phone, subject=subject, msg=message, date=datetime.now(), email=email, user_id=user.id)
                    db.session.add(entry)
                    db.session.commit()
                    user_notfiy = user_login.query.filter_by(username=session['user']).first()
                    user_notfiy1 = Contact.query.filter_by(user_id=user_notfiy.id).first()
                    notify1 = notifications(name="Contact-us --> " + session['user'],
                                           msg="The User as given us feedback-suggestions, To check his details go to dashboard",
                                           link="/adm_support_view/", record=user_notfiy1.id)
                    db.session.add(notify1)
                    db.session.commit()
                    flash('Your feedback has been submitted!',"success")
                    smtp_data = smtp_config(smtp=1)
                    app.config.update(dict(
                        MAIL_SERVER=smtp_data[2],
                        MAIL_PORT=smtp_data[3],
                        MAIL_USE_TLS=smtp_data[4],
                        MAIL_USERNAME=smtp_data[0],
                        MAIL_PASSWORD=smtp_data[1],
                    ))
                    mail.init_app(app)
                    mail.send_message('New message from ' + name,
                                      sender=email,
                                      recipients=[params['gmail-user']],
                                      body='From : ' + name + '\n' + message + "\n" + "\n" + phone
                                      )
                    #send_mail_flask([params['gmail-user']], subject, 'terms_and_conditions.html')
                return render_template('contact.html')
            else:
                return redirect('/login')



@utils.route("/help", methods=['GET', 'POST'])
def help():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if 'user' in session:
            return render_template('help.html')
        else:
            return redirect('/login')


@utils.route("/about")
def about():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if 'user' in session:
            return render_template('help.html')
        else:
            return redirect('/login')


@utils.route("/terms_and_conditions")
def terms_conditions():
    return render_template('terms_and_conditions.html')

@utils.route("/disclaimer")
def disclaimer():
    return render_template('disclaimer.html')


@utils.route("/html_sender")
def html_sender():
    send_mail_flask([params['gmail-user']], 'Registration Successful', 'mail_sender/html_sen.html',name='rion')
    return render_template('disclaimer.html')


def send_mail_flask(to,subject,template,**kwargs):
    msg = Message(subject=subject,sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template(template, **kwargs)
    mail.send(msg)


@utils.route("/user_response",methods=['GET','POST'])
def user_response():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if request.method == 'POST':
            fname = request.form.get('fname')
            lname = request.form.get('lname')
            gender = request.form.get('gender')
            agent = request.form.get('agent')
            feed = request.form.get('feed')
            redeemcode = redeemcodes.query.first()
            data = feedback(fname=fname,lname=lname,gender=gender,agent=agent,feed=feed,redeemcode=redeemcode)
            transfer = active_codes(redeemcode=redeemcode)
            db.session.add(data)
            db.session.add(transfer)
            db.session.delete(data)
            db.session.commit()
        return render_template('disclaimer.html')


@utils.route("/active_code",methods=['GET','POST'])
def active_code():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        if request.method == 'POST':
            code = request.form.get('code')
            data = active_codes.query.filter_by(redeemcode=code).first()
            if data:
                user = user_login.query.filter_by(username=session['user']).first()
                user.subscription = 'beginner'
                N = 7
                user.redeemcode = ''.join(secrets.choice(string.ascii_uppercase + string.digits) for i in range(N))
                db.session.commit()
            return render_template('disclaimer.html')