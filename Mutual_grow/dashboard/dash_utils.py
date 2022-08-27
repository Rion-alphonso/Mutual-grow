import secrets
import string
from flask import render_template, request, session, redirect, url_for, flash, Blueprint
import os
from flask_mail import Message
from Mutual_grow import bcrypt,db,mail,params
from Mutual_grow.user.modules import user_login, referrals, redeemcodes
from Mutual_grow.utils.modules import Contact
from Mutual_grow.dashboard.modules import notifications,profit_loss

dash_utils = Blueprint('dash_utils', __name__)


@dash_utils.route("/adm_profit_chart",methods=['GET','POST'])
def adm_profit_chart():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.first()
        data = profit_loss.query.all()
        total = 0
        mid = 0
        top = 0
        debit = 0
        amount = 0
        credit = 0
        for data in data:
            amount = amount + data.amount
            mid = mid + data.mid
            top = top + data.top
            debit = debit + data.debit
            credit = credit + data.credit
            total = total + data.total
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        profit = profit_loss.query.all()
        return render_template("dashboard/adm_profit_chart.html", user_data=user_data,sup=sup,
                               title='Profit | Dashboard',amount=amount,total=total,mid=mid,top=top,debit=debit,
                               credit=credit,data1=data,profit=profit)
    else:
        return redirect("/admin_login")


@dash_utils.route("/adm_per_day_profit",methods=['GET','POST'])
def adm_per_day_profit():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.first()
        data = profit_loss.query.order_by(profit_loss.id.desc()).all()
        profit = profit_loss.query.order_by(profit_loss.id.desc()).all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/per_day_profit.html", title='Profit | Dashboard', sup=sup,user_data=user_data,data=data,profit=profit)


@dash_utils.route("/adm_notifications",methods=['GET','POST'])
def adm_notification():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.first()
        notify = notifications.query.all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/ui-notification.html", user_data=user_data,sup=sup,
                               notify=notify, title='Notification | Dashboard')
    else:
            return redirect("/admin_login")


@dash_utils.route("/notify_delete/<int:id>",methods=['GET','POST'])
def adm_notification_delete(id):
    if ('admin' in session):
        notify = notifications.query.filter_by(id=id).first()
        db.session.delete(notify)
        db.session.commit()
        return redirect('/adm_notifications')
    else:
        return redirect("/admin_login")


@dash_utils.route("/notify_clear",methods=['GET','POST'])
def adm_notification_clear():
    if ('admin' in session):
        notify = notifications.query.all()
        for notify in notify:
            db.session.delete(notify)
            db.session.commit()
        return redirect('/adm_notifications')
    else:
        return redirect("/admin_login")



@dash_utils.route("/redeemcode", methods=['GET', 'POST'])
def redeemcode():
    if 'admin' in session:
      data = redeemcodes.query.all()
      if request.method == 'POST':
          search = request.form.get('search')
          return redirect('/adm_search_res/' + search)
      return render_template("dashboard/redeempage.html",data=data,total=len(data),title='Redeem | Dashboard')


@dash_utils.route("/redeemcode/generate_codes/accepted", methods=['GET', 'POST'])
def redeemcode_gen():
    if 'admin' in session:
        for i in range(1,100):
            N = 10
            res = ''.join(secrets.choice(string.ascii_uppercase + string.digits) for i in range(N))
            data = redeemcodes(redeemcode=res)
            db.session.add(data)
            db.session.commit()
    return redirect("/redeemcode")


@dash_utils.route("/adm_redeem_cancel/<int:id>",methods=["GET","POST"])
def adm_redeem_delete(id):
    if 'admin' in session:
        data = redeemcodes.query.filter_by(id=id).first()
        db.session.delete(data)
        db.session.commit()
        return redirect("/redeemcode")


@dash_utils.route("/adm_promotion", methods=["GET","POST"])
def adm_promotion():
    if ('admin' in session):
        check_dis = 'disabled'
        if request.method == 'POST':
            user_data = user_login.query.all()
            subject = request.form.get("sub")
            msg = request.form.get("msg")
            for data in user_data:
                mail.send_message(subject,
                                  sender=params['gmail-user'],
                                  recipients=[data.email],
                                  body="Dear Customer" + "\t" + data.firstname + "," + "\n" + "this is a demo msg," + "\n" + msg + "\n" +  "Your Subscription has been activated for 30 days, To enjoy more Upgrade you plan! " + "\n" + "\n" + "\n" + "Thankyou" + "\n" + "From" + "\n" + "R&R Mutual Grow"
                                  )
            return redirect("/adm_promotion")
        return render_template("dashboard/promotions.html",title='Promotions | Dashboard',disabled=check_dis)


@dash_utils.route("/adm_promotion_html", methods=["GET","POST"])
def adm_promotion_html():
    if ('admin' in session):
        check_dis = 'disabled'
        if request.method == 'POST':
            user_data = user_login.query.all()
            subject = request.form.get("sub")
            f = request.files['file1']
            f.save(os.path.join('.\\Mutual_grow\\static\\html_temp',
                                f.filename))
            for data in user_data:
                send_mail_htmlmail([data.email], subject, template='mail_sender/'+f.filename)
            return redirect("/adm_promotion")
        return render_template("dashboard/adm_promotions_html.html",title='Promotions | Dashboard',
                               disabled=check_dis)


def send_mail_htmlmail(to,subject,template,**kwargs):
    msg = Message(subject=subject,sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template(template, **kwargs)
    mail.send(msg)