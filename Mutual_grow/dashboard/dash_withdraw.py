from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow import bcrypt, db, params, mail, smtp_config,app
from Mutual_grow.payment.modules import withdraw
from Mutual_grow.user.modules import user_login,referrals,user_message_center,transactions
from Mutual_grow.utils.modules import Contact
from Mutual_grow.dashboard.modules import profit_loss
from flask_mail import Message

dash_widraw = Blueprint('dash_widraw', __name__)


#withdraw main page
@dash_widraw.route("/adm_withdraw",methods=['GET','POST'])
def adm_withdraw():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = withdraw.query.order_by(withdraw.id.desc()).all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/adm_withdraw.html", user=user_data ,sup=sup, title='Withdraw | Admin')
    else:
            return redirect("/admin_login")


# view perticular row data -- view --> option
@dash_widraw.route("/adm_withdraw_view/<int:id>",methods=['GET','POST'])
def adm_support_view(id):
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = withdraw.query.filter_by(id=id).first()
        data = user_login.query.filter_by(id=user_data.user_id).first()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/withdraw_view.html",sup=sup, user=user_data,data=data, title='withdraw | Admin')
    else:
        return redirect("/admin_login")


#reply to users through mail -->option
@dash_widraw.route("/withdraw_mail/<int:id>", methods=['GET', 'POST'])
def withdraw_mail(id):
    if ('admin' in session):
        check_dis = 'disabled'
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = withdraw.query.filter_by(id=id).first()
        data = user_login.query.filter_by(id=user_data.user_id).first()
        if request.method == 'POST':
            name = request.form.get('name')
            email = request.form.get('email')
            subject = request.form.get('sub')
            msg = request.form.get('msg')
            smtp_data = smtp_config(smtp=1)
            app.config.update(dict(
                MAIL_SERVER=smtp_data[2],
                MAIL_PORT=smtp_data[3],
                MAIL_USE_TLS=smtp_data[4],
                MAIL_USERNAME=smtp_data[0],
                MAIL_PASSWORD=smtp_data[1],
            ))
            mail.init_app(app)
            mail.send_message(subject,
                              sender=params['gmail-user'],
                              recipients=[email],
                              body="Dear " + str(name) + "," + "\n" + str(msg) + "\n" + "Thanks & Reguards" + "\n" + "R&R Mutual Grow"
                              )
            return redirect("/adm_withdraw")
        return render_template("dashboard/reply_users.html",sup=sup, user=user_data, data=data, title='Withdraw | Admin',
                               disabled=check_dis)
    else:
        return redirect("/admin_login")


#approve status -->option
@dash_widraw.route("/withdraw_approve/<int:id>", methods=['GET', 'POST'])
def withdraw_approve(id):
    if ('admin' in session):
        data = withdraw.query.filter_by(id=id).first()
        data.status = 'Approved'
        widraw = user_login.query.filter_by(id=data.user_id).first()
        #widraw.balance = widraw.balance - data.amount
        #db.session.commit()
        message = user_message_center(user_id=widraw.id, entry='Withdrawal of '+ str(data.amount) + 'Rs is successful',
                                      category='success')
        trans = transactions(user_id=widraw.id, transaction="Withdrawal", amount=data.amount,
                             category='danger')
        db.session.add(trans)
        db.session.add(message)
        db.session.commit()
        send_mail_with([widraw.email], 'Payment has been Done!', 'mail_sender/withdraw.html',
                      name=widraw.firstname, date=data.date, amount=data.amount,tax_amount=data.tax_amount)
        '''mail.send_message("Amount Withdrawal Request is Accepted",
                          sender=params['gmail-user'],
                          recipients=[widraw.email],
                          body="Dear Customer" + " \t" + str(widraw.firstname) + "," + "\n" + "<h3>  Your withdrwal request As been accepted</h3>" + "<h3> Your Amount has been sent within a hour </h3>" + "\n" + "Thankyou" + "\n" + "From" + "\n" + "R&R Mutual Grow"
                          )'''
        return redirect("/adm_withdraw")

    else:
        return redirect("/admin_login")


#decline status-->option
@dash_widraw.route("/withdraw_decline/<int:id>", methods=['GET', 'POST'])
def withdraw_decline(id):
    if ('admin' in session):
        data = withdraw.query.filter_by(id=id).first()
        data.status = 'Rejected'
        db.session.commit()
        user_data = user_login.query.filter_by(id=data.user_id).first()
        user_data.balance = user_data.balance + data.amount
        db.session.commit()
        send_mail_fail([user_data.email], 'Payment has been Declined!', 'mail_sender/withdraw_reject.html',
                       name=user_data.firstname)
        message = user_message_center(user_id=user_data.id, entry='Withdrawal of ' + str(data.amount) + 'Rs is unsuccessful',
                                      category='danger')
        trans = transactions(user_id=user_data.id, transaction="Withdrawal return", amount=data.amount,
                             category='success')
        db.session.add(trans)
        db.session.add(message)
        db.session.commit()
        return redirect('/adm_withdraw')
    else:
        return redirect("/admin_login")


def send_mail_with(to,subject,template,amount,date,tax_amount,**kwargs):
    msg = Message(subject=subject,sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template(template, amount=amount,tax_amount=tax_amount,date=date,**kwargs)
    mail.send(msg)

def send_mail_fail(to,subject,template,**kwargs):
    msg = Message(subject=subject,sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template(template, **kwargs)
    mail.send(msg)


#delete record -->option
@dash_widraw.route("/withdraw_delete/<int:id>", methods=['GET', 'POST'])
def withdraw_delete(id):
    if ('admin' in session):
        pay_data = withdraw.query.filter_by(id=id).first()
        db.session.delete(pay_data)
        db.session.commit()
        return redirect('/adm_withdraw')
    else:
        return redirect("/admin_login")
