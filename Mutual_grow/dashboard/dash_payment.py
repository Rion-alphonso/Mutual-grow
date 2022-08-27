import secrets
import string
import datetime
from flask_mail import Message
from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow.payment.modules import withdraw,user_payments,payment_links,users_mgcoins
from Mutual_grow.user.modules import user_login,referrals,user_message_center,transactions
from Mutual_grow.utils.modules import Contact
from Mutual_grow.dashboard.modules import profit_loss
from Mutual_grow import db, mail, params, smtp_config,app
from Mutual_grow.dashboard.dash_withdraw import send_mail_fail


dash_pay = Blueprint('dash_pay', __name__)

# dashboard payment main page
@dash_pay.route("/adm_payments",methods=['GET','POST'])
def adm_payments():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_payments.query.order_by(user_payments.id.desc()).all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/adm_payments.html", user=user_data,sup=sup, title='Payments | Admin')
    else:
            return redirect("/admin_login")

@dash_pay.route("/adm_payment_app_view",methods=['GET','POST'])
def adm_payments_app():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_payments.query.filter_by(status='approved').order_by(user_payments.id.desc()).all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/adm_payment_app.html", user=user_data,sup=sup, title='Payments | Admin')
    else:
            return redirect("/admin_login")

@dash_pay.route("/adm_payment_rej_view",methods=['GET','POST'])
def adm_payments_rej():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_payments.query.filter_by(status='rejected').order_by(user_payments.id.desc()).all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/adm_payments_rej.html", user=user_data,sup=sup, title='Payments | Admin')
    else:
            return redirect("/admin_login")

@dash_pay.route("/adm_payment_pen_view",methods=['GET','POST'])
def adm_payments_pen():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_payments.query.filter_by(status='pending').order_by(user_payments.id.desc()).all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/adm_payments_pending.html", user=user_data,sup=sup, title='Payments | Admin')
    else:
            return redirect("/admin_login")

# particular record view --> option
@dash_pay.route("/adm_payments_view/<int:id>",methods=['GET','POST'])
def adm_payments_view(id):
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_payments.query.filter_by(id=id).first()
        data = user_login.query.filter_by(id=user_data.user_id).first()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/payments_view.html",sup=sup, user=user_data,data=data, title='Payments | Admin')
    else:
            return redirect("/admin_login")


# sending mails to particular users --> option
@dash_pay.route("/payments_mail/<int:id>", methods=['GET', 'POST'])
def payment_mail(id):
    if ('admin' in session):
        check_dis = 'disabled'
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_payments.query.filter_by(id=id).first()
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
                              body="Dear Customer" + str(name) + "," + "\n" + str(msg) + "\n" + "Thanks & Regards" +"\n" +"R&R Mutual Grow"
                              )
            return redirect("/adm_payments")
        return render_template("dashboard/reply_users.html",sup=sup, user=user_data, data=data, title='Payments | Admin',
                               disabled=check_dis)
    else:
        return redirect("/admin_login")


# Approve particular record ---> option
@dash_pay.route("/payments_approve/<int:id>", methods=['GET', 'POST'])
def payment_approve(id):
    if ('admin' in session):
        # accessing payment details of particular user
        data = user_payments.query.filter_by(id=id).first()
        # approving the status
        data.status ='approved'
        db.session.commit()
        mg_data = users_mgcoins.query.filter_by(user_id=data.user_id).first()

        user_plans = user_login.query.filter_by(id=data.user_id).first()
        message = user_message_center(user_id=data.user_id, entry='Purchased plan is successful', category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
        trans = transactions(user_id=data.user_id, transaction="Plan Purchased", amount=data.amount, category='danger')
        db.session.add(trans)
        db.session.add(message)
        db.session.commit()
        send_mail_pay([user_plans.email], 'Payment has been Approved', 'mail_sender/payment.html',
                      name=user_plans.firstname, orderid=data.order_id, amount=data.amount)
        if user_plans.subscription:
            refer_del = referrals.query.filter_by(user_id=user_plans.id).first()
            """if refer_del.sub1 or refer_del.sub1 == '':
                refer_del.sub1 = ''
                refer_del.sub2 = ''
                db.session.commit()"""
        if data.subscription == 'sub10':
            user_plans.subscription = 'beginner'
            user_plans.mg_coins = user_plans.mg_coins + 10
            if mg_data:
                mg_data.limit = int(mg_data.limit) + 10
            db.session.commit()
        elif data.subscription == 'sub30':
            user_plans.subscription = 'enhanced'
            user_plans.mg_coins = user_plans.mg_coins + 30
            if mg_data:
                mg_data.limit = int(mg_data.limit) + 10
            db.session.commit()
        elif data.subscription == 'sub100':
            user_plans.subscription = 'ultimate'
            user_plans.mg_coins = user_plans.mg_coins + 100
            if mg_data:
                mg_data.limit = int(mg_data.limit) + 10
            db.session.commit()
        elif data.subscription == 'sub250':
            user_plans.subscription = 'expert'
            user_plans.mg_coins = user_plans.mg_coins + 250
            if mg_data:
                mg_data.limit = int(mg_data.limit) + 10
            db.session.commit()
        elif data.subscription == 'sub500':
            user_plans.subscription = 'experienced'
            user_plans.mg_coins = user_plans.mg_coins + 500
            if mg_data:
                mg_data.limit = int(mg_data.limit) + 10
            db.session.commit()
        elif data.subscription == 'sub1000':
            user_plans.subscription = 'professional'
            user_plans.mg_coins = user_plans.mg_coins + 1000
            if mg_data:
                mg_data.limit = int(mg_data.limit) + 10
            db.session.commit()
        else:
            flash('something went wrong')
        if user_plans.referral_code == '' or user_plans.referral_code == None:
        #giving referral code to the user!
            N = 7 # 7 alpha-charachter long referral code
            # it will give us a random 7 char long referral code
            res = ''.join(secrets.choice(string.ascii_uppercase + string.digits) for i in range(N))
            # accessing user acc and add a referral code
            ref_data = user_login.query.filter_by(id=data.user_id).first()
            ref_data.referral_code = res
            db.session.commit()

        # accessing referrals table of same particular person
        refer_data = referrals.query.filter_by(user_id=data.user_id).first()
        # checking whether sub1 field is contain something

        if refer_data.sub1:
            # searching mid person using sub1 user id
            mid = user_login.query.filter_by(id=refer_data.sub1).first()
            # adding +5rs to user wallet(balance)
            checkdata = referrals.query.filter_by(user_id=mid.id).first()

            if ((checkdata.success_refer + 1) % 4) != 0:
                get_sub = sub_value(data.subscription)
                mid.balance = mid.balance + get_sub
                refer_sub1 = referrals.query.filter_by(user_id=mid.id).first()
                refer_sub1.total_earn = refer_sub1.total_earn + get_sub
                mid.total_earn = mid.total_earn + get_sub + (mg_value(data.subscription)/2)
                refer_sub1.success_refer = refer_sub1.success_refer + 1
                mg_coins_data = users_mgcoins.query.filter_by(user_id=mid.id).first()
                mg_coins_data.taken = mg_coins_data.taken + 1

                db.session.commit()
                message = user_message_center(user_id=mid.id, entry=user_plans.firstname + ' Purchased plan is successful',
                                              category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                trans = transactions(user_id=mid.id, transaction="Friend Referral", amount=float(data.amount) / 2,
                                     category='success')
                db.session.add(message)
                db.session.add(trans)
                db.session.commit()

            else:
                get_sub = sub_value(data.subscription)
                mid.balance = mid.balance + (get_sub * 2)
                refer_sub1 = referrals.query.filter_by(user_id=mid.id).first()
                refer_sub1.total_earn = refer_sub1.total_earn + get_sub + (mg_value(data.subscription)/2)
                refer_sub1.success_refer = refer_sub1.success_refer + 1
                db.session.commit()
                message = user_message_center(user_id=mid.id,
                                              entry=user_plans.firstname + ' Purchased plan is successful',
                                              category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                trans = transactions(user_id=mid.id, transaction="Friend Referral", amount=float(data.amount) / 2,
                                     category='success')
                db.session.add(message)
                db.session.add(trans)
                db.session.commit()

            # checking whether sub1 field is contain something
            if refer_data.sub2:
                # searching top person using sub2 user id
                top = user_login.query.filter_by(id=refer_data.sub2).first()
                refer_sub2 = referrals.query.filter_by(user_id=mid.id).first()
                # adding 10% to user wallet(MG_Coins)
                top.mg_coins = top.mg_coins + mg_value(data.subscription)
                refer_sub2.total_earn = refer_sub2.total_earn + mg_value(data.subscription)
                top.total_earn = top.total_earn + mg_value(data.subscription)
                refer_sub2.sub_refers = refer_sub2.sub_refers + 1
                db.session.commit()
                message = user_message_center(user_id=top.id,
                                              entry=user_plans.firstname + ' Purchased plan is successful',
                                              category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                trans = transactions(user_id=top.id, transaction="Friend Referrel", amount=(float(data.amount)/10)*2,
                                     category='success',type='mg')
                db.session.add(trans)
                db.session.add(message)
                db.session.commit()
        mail_temp = user_login.query.filter_by(id=data.user_id).first()
        '''mail.send_message("Payment has been Approved",
                          sender=params['gmail-user'],
                          recipients=[mail_temp.email],
                          body="Dear Customer" +"\t"+ mail_temp.firstname + "," + "\n" + "Your payment has been Approved," + "\n" + "Your Subscription has been activated "+ "\n" +"Your plan is :" + "\t" + user_plans.subscription + " To enjoy more Upgrade you plan! " + "\n" + "Thankyou" + "\n" + "From" + "\n" + "R&R Mutual Grow"
                          )'''
        pay_amount = 0
        pay_pass = profit_loss.query.order_by(profit_loss.id.desc()).first()
        balance = pay_pass.balance
        mid =0
        top =0
        debit =0
        credit = 0
        total = 0
        if data.amount == 10:
            pay_amount = 10
            checkdata = referrals.query.filter_by(user_id=data.user_id).first()
            profit_data = profit_loss.query.order_by((profit_loss.balance).desc()).first()
            if checkdata.sub1:
                if ((checkdata.success_refer) + 1 % 4) == 0:
                    mid = 10
                    debit = 0
                    credit = 0
                    total = 10
                    balance = balance + credit
                else:
                    mid = 5
                    debit = 0
                    credit = 5
                    total = 10
                    balance = balance + credit
            else:
                mid = 0
                debit = 0
                credit = 10
                total = 10
                balance = balance + credit
        elif data.amount == 30:
            pay_amount = 30
            checkdata = referrals.query.filter_by(user_id=data.user_id).first()
            profit_data = profit_loss.query.order_by((profit_loss.balance).desc()).first()
            if checkdata.sub1:
                if ((checkdata.success_refer) + 1 % 4) == 0:
                    mid = 30
                    debit = 0
                    credit = 0
                    total = 30
                    balance = balance + credit
                else:
                    mid = 15
                    debit = 0
                    credit = 15
                    total = 30
                    balance = balance + credit
            else:
                mid = 0
                debit = 0
                credit = 30
                total = 30
                balance = balance + credit
        elif data.amount == 100:
            pay_amount = 100
            checkdata = referrals.query.filter_by(user_id=data.user_id).first()
            profit_data = profit_loss.query.order_by((profit_loss.balance).desc()).first()
            if checkdata.sub1:
                if ((checkdata.success_refer) + 1 % 4) == 0:
                    mid = 100
                    debit = 0
                    credit = 0
                    total = 100
                    balance = balance + credit
                else:
                    mid = 50
                    debit = 0
                    credit = 50
                    total = 100
                    balance = balance + credit
            else:
                mid = 0
                debit = 0
                credit = 100
                total = 100
                balance = balance + credit
        elif data.amount == 250:
            pay_amount = 250
            checkdata = referrals.query.filter_by(user_id=data.user_id).first()
            profit_data = profit_loss.query.order_by((profit_loss.balance).desc()).first()
            if checkdata.sub1:
                if ((checkdata.success_refer) + 1 % 4) == 0:
                    mid = 250
                    debit = 0
                    credit = 0
                    total = 250
                    balance = balance + credit
                else:
                    mid = 125
                    debit = 0
                    credit = 125
                    total = 250
                    balance = balance + credit
            else:
                mid = 0
                debit = 0
                credit = 250
                total = 250
                balance = balance + credit
        elif data.amount == 500:
            pay_amount = 500
            checkdata = referrals.query.filter_by(user_id=data.user_id).first()
            profit_data = profit_loss.query.order_by((profit_loss.balance).desc()).first()
            if checkdata.sub1:
                if ((checkdata.success_refer) + 1 % 4) == 0:
                    mid = 500
                    debit = 0
                    credit = 0
                    total = 500
                    balance = balance + credit
                else:
                    mid = 250
                    debit = 0
                    credit = 250
                    total = 500
                    balance = balance + credit
            else:
                mid = 0
                debit = 0
                credit = 500
                total = 500
                balance = balance + credit
        elif data.amount == 1000:
            pay_amount = 1000
            checkdata = referrals.query.filter_by(user_id=data.user_id).first()
            profit_data = profit_loss.query.order_by((profit_loss.balance).desc()).first()
            if checkdata.sub1:
                if ((checkdata.success_refer) + 1 % 4) == 0:
                    mid = 1000
                    debit = 0
                    credit = 0
                    total = 1000
                    balance = balance + credit
                else:
                    mid = 500
                    debit = 0
                    credit = 500
                    total = 1000
                    balance = balance + credit
            else:
                mid = 0
                debit = 0
                credit = 1000
                total = 1000
                balance = balance + credit
        else:
            pay_amount = 0
        state = profit_loss(transactions="Payment for subscription",amount=data.amount,mid=mid,top=0,debit=debit,credit=credit,total=total,balance=balance)
        db.session.add(state)
        db.session.commit()
        return redirect("/adm_payments")
    else:
        return redirect("/admin_login")


# Decline particular user request(record) --> option
@dash_pay.route("/payments_decline/<int:id>", methods=['GET', 'POST'])
def payment_decline(id):
    if ('admin' in session):
        data = user_payments.query.filter_by(id=id).first()
        data.status = 'Rejected'
        db.session.commit()
        message = user_message_center(user_id=data.user_id, entry='Purchase plan is Unsuccessfull', category='danger',time=datetime.datetime.now().strftime("%H:%M:%S"))
        db.session.add(message)
        db.session.commit()
        mail_temp = user_login.query.filter_by(id=data.user_id).first()
        send_mail_fail([mail_temp.email], 'Payment has been Declined!', 'mail_sender/payment_reject.html',
                       name=mail_temp.firstname)
        '''mail.send_message("Payment has been Rejected",
                          sender=params['gmail-user'],
                          recipients=[mail_temp.email],
                          body="Dear Customer" + "\t" + str(mail_temp.firstname) + "," + "\n" + "Your payment has been Rejected," + "\n" + "Sorry for the inconvience, If Amount has been deducted from your account then it will be credited within working 2 days " + "\n" + "\n" + "Thanks & Regurds"  + "\n" + "R&R Mutual Grow"
                          )'''
        user_data = user_login.query.filter_by(id=data.user_id).first()
        user_data.category = 'false'
        db.session.commit()
        return redirect("/adm_payments")
    else:
        return redirect("/admin_login")

def send_mail_pay(to,subject,template,amount,orderid,**kwargs):
    msg = Message(subject=subject,sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template(template, amount=amount,orderid=orderid,**kwargs)
    mail.send(msg)

# delete particular user request --> option
@dash_pay.route("/payments_delete/<int:id>", methods=['GET', 'POST'])
def payment_delete(id):
    if ('admin' in session):
        pay_data = user_payments.query.filter_by(id=id).first()
        db.session.delete(pay_data)
        db.session.commit()
        return redirect('/adm_payments')
    else:
        return redirect("/admin_login")


def sub_value(argument):
    value = 0
    if argument == 'sub10':
        value = 5
    elif argument == 'sub30':
        value = 15
    elif argument == 'sub100':
        value = 50
    elif argument == 'sub250':
        value = 125
    elif argument == ' sub500':
        value = 250
    elif argument == 'sub1000':
        value = 500
    else:
        value = None

    return (value)

def mg_value(argument):
    value = 0
    if argument == 'sub10':
        value = 2
    elif argument == 'sub30':
        value = 6
    elif argument == 'sub100':
        value = 20
    elif argument == 'sub250':
        value = 50
    elif argument == ' sub500':
        value = 100
    elif argument == 'sub1000':
        value = 200
    else:
        value = None

    return (value)