from flask import render_template, request, session, redirect, url_for,flash,Blueprint
from datetime import datetime
from datetime import date,time
now = datetime.now()
import json
import datetime
from Mutual_grow.payment.modules import user_payments,withdraw,payment_links,users_mgcoins
from Mutual_grow.user.modules import user_login,referrals,user_message_center,transactions
from Mutual_grow.dashboard.modules import profit_loss
from Mutual_grow.dashboard.modules import notifications, adm_maintainance
from Mutual_grow.payment.forms import payment_confirm_Form
from Mutual_grow import db,app

payment = Blueprint('payment', __name__)


with open('Mutual_grow/config.json', 'r') as c:
    params = json.load(c)["params"]
app.config['UPLOAD_FOLDER'] = params['upload_location']


# payment main page
@payment.route("/payments", methods=['GET', 'POST'])
def pay_main():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                data = referrals.query.filter_by(username=session['user']).first()
                if user_data.category == 'false':
                    if data.sub1:
                        user_data = user_login.query.filter_by(id=data.sub1).first()
                        if user_data.subscription == 'beginner':
                            session['amount'] = 10
                        elif user_data.subscription == 'enhanced':
                            session['amount'] = 30
                        elif user_data.subscription == 'ultimate':
                            session['amount'] = 100
                        elif user_data.subscription == 'expert':
                            session['amount'] = 250
                        elif user_data.subscription == 'experienced':
                            session['amount'] = 500
                        elif user_data.subscription == 'professional':
                            session['amount'] = 1000
                        else:
                            flash("something went wrong","danger")
                        return redirect("/payments/payment_online")
                return render_template('payment.html',title='Payment | Mutual Grow',active_plan=user_data.subscription)
            else:
                return redirect('/login')
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


# payment subscription selection between 3 option
@payment.route("/payments/<string:name>", methods=['GET', 'POST'])
def pay_module2(name):
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                amount = 0
                if name == 'beginner':
                    amount = 10
                elif name == 'enhanced':
                    amount = 30
                elif name == 'ultimate':
                    amount = 100
                elif name == 'expert':
                    amount = 250
                elif name == 'experienced':
                    amount = 500
                elif name == 'professional':
                    amount = 1000
                else:
                    flash('something went wrong! try again','warning')
                    return redirect(url_for("payment.pay_main"))
                session['amount'] = amount
                return redirect('/payments/payment_online')
            else:
                return redirect('/login')
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


# processing the payment
@payment.route("/payments/payment_online", methods=['GET', 'POST'])
def pay_module3():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            form = payment_confirm_Form()
            if 'user' in session:
                global link1
                paylink_10 = payment_links.query.filter_by(category='sub10').first()
                paylink_30 = payment_links.query.filter_by(category='sub30').first()
                paylink_100 = payment_links.query.filter_by(category='sub100').first()
                paylink_250 = payment_links.query.filter_by(category='sub250').first()
                paylink_500 = payment_links.query.filter_by(category='sub500').first()
                paylink_1000 = payment_links.query.filter_by(category='sub1000').first()
                link1 =''
                if session['amount'] == 10:
                    link1 = paylink_10.links
                    session['rm_link'] = paylink_10.links
                    session['pay_link'] = "sub10"
                    #return webbrowser.open_new_tab("https://paytm.me/E34-Ar4")
                elif session['amount'] == 30:
                    link1 = paylink_30.links
                    session['rm_link'] = paylink_30.links
                    session['pay_link'] = "sub30"
                    #return webbrowser.open_new_tab("https://paytm.me/mQ-x4QN")
                elif session['amount'] == 100:
                        link1 = paylink_100.links
                        session['rm_link'] = paylink_100.links
                        session['pay_link'] = "sub100"
                        #return webbrowser.open_new_tab("https://paytm.me/8gIr-dk")
                elif session['amount'] == 250:
                        link1 = paylink_250.links
                        session['rm_link'] = paylink_250.links
                        session['pay_link'] = "sub250"
                elif session['amount'] == 500:
                        link1 = paylink_500.links
                        session['pay_link'] = "sub500"
                        session['rm_link'] = paylink_500.links
                elif session['amount'] == 1000:
                        link1 = paylink_1000.links
                        session['rm_link'] = paylink_1000.links
                        session['pay_link'] = "sub1000"
                else:
                    return render_template('maintain.html')
                if form.validate_on_submit():
                        order_id = form.order_id.data
                        date1 = date.today()
                        time1 = now.strftime("%H:%M:%S")
                        data = user_login.query.filter_by(username=session['user']).first()
                        data.category = 'true'
                        db.session.commit()
                        data1 = user_payments(user_id=data.id,username=session['user'],amount=session['amount'],subscription=session['pay_link'],order_id=order_id,date=date1,time=time1)
                        db.session.add(data1)
                        db.session.commit()
                        message = user_message_center(user_id=data.id,entry='Purchased plan is pending',category='warning',
                                                      time=datetime.datetime.now().strftime("%H:%M:%S"))
                        db.session.add(message)
                        db.session.commit()
                        user_notfiy = user_login.query.filter_by(username=session['user']).first()
                        user_payment = user_payments.query.filter_by(user_id=data.id).order_by(user_payments.id.desc()).first()
                        notify = notifications(name="Payments --> " + session['user'],
                                               msg="The User as request for subscription, To check his details go to user option in dashboard",
                                               link="/adm_payments_view/", record=user_payment.id)
                        db.session.add(notify)
                        db.session.commit()
                        return redirect('/payment_done')

            return render_template('payment_confirm.html',username=session['user'],link1=link1,amount=session['amount'],
                                       title='Payment | Mutual Grow',form=form)

    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


# payment success page
@payment.route("/payment_done")
def payment_sucessful():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:

            pay = payment_links.query.filter_by(links=session['rm_link']).first()
            if pay:
                db.session.delete(pay)
                db.session.commit()

            if request.method == 'POST':

                return redirect('/home')
            return render_template('success_pay.html',title="Payment | Mutual Grow")
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


@payment.route("/demo")
def demo():
    return render_template('dashboard/demo.html')


# user withdraw main page
@payment.route("/withdraw", methods=['GET', 'POST'])
def withdraw1():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                if request.method == 'POST':
                    amount = request.form.get('amount')
                    phone = request.form.get('phone')
                    upi_id = request.form.get('upi')
                    if float(amount) > user_data.balance:
                        flash("Insufficient balance","danger")
                        return redirect("/withdraw")
                    if float(amount) < 5.00:
                        flash("Minimum widthdrawal amount is 5rs", "danger")
                        return redirect("/withdraw")
                    if upi_id:
                        tax_percentage = 3
                        tax_amount = float(amount) * float(tax_percentage) / 100
                        data = withdraw(user_id=user_data.id,amount=amount,tax_amount=float(amount)-float(tax_amount),phone=phone,upi_id=upi_id,status="pending",
                                        time=datetime.datetime.now().strftime("%H:%M:%S"))
                        db.session.add(data)
                        db.session.commit()
                        user_data.balance = float(user_data.balance) - float(amount)
                        db.session.commit()
                        message = user_message_center(user_id=user_data.id, entry='Withdrawal of '+ str(amount) + ' Rs is pending',
                                                      category='warning',time=datetime.datetime.now().strftime("%H:%M:%S"))
                        db.session.add(message)
                        db.session.commit()
                        user_notfiy = user_login.query.filter_by(username=session['user']).order_by(user_login.id.desc()).first()
                        notify = notifications(name="Withdrawal --> " + session['user'],
                                               msg="The User as request for subscription, To check his details go to user option in dashboard",
                                               link="/adm_payments_view/", record=user_notfiy.id)
                        db.session.add(notify)
                        db.session.commit()
                        flash("Withdrawal request has been generated","success")
                    else:
                        tax_percentage = 3
                        tax_amount = float(amount) * float(tax_percentage) / 100
                        data = withdraw(user_id=user_data.id, amount=amount,tax_amount=float(amount)-float(tax_amount), phone=phone, status="pending")
                        db.session.add(data)
                        db.session.commit()
                        user_data.balance = float(user_data.balance) - float(amount)
                        db.session.commit()
                        message = user_message_center(user_id=user_data.id, entry='Withdrawal of ' + str(amount) + ' Rs is pending',
                                                      category='warning',time=datetime.datetime.now().strftime("%H:%M:%S"))
                        db.session.add(message)
                        db.session.commit()
                        user_notfiy = user_login.query.filter_by(username=session['user']).first()
                        notify = notifications(name="Withdrawal --> " + session['user'],
                                               msg="The User as request for Withdrawal, To check his details go to user option in dashboard",
                                               link="/adm_withdraw_view/", record=user_notfiy.id)
                        db.session.add(notify)
                        db.session.commit()
                        flash("Withdrawal request has been generated", "success")
                return render_template('withdraw.html', title='Withdraw | R&R Mutual grow',data=user_data)
            else:
                return redirect('/login')
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


@payment.route("/exchange", methods=['GET', 'POST'])
def covert_mg():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                refer = referrals.query.filter_by(user_id=user_data.id).first()
                mg_data = users_mgcoins.query.filter_by(user_id=user_data.id).first()
                remaining = mg_data.limit - mg_data.taken
                if remaining <= 0:
                    refer_show = 0
                else:
                    refer_show = remaining

                if request.method == 'POST':
                    mg_coins = request.form.get('coins')
                    amount = request.form.get('amount')
                    if float(mg_coins) > user_data.mg_coins:
                        flash("Insufficient MG Coins","danger")
                        return redirect("/exchange")
                    remaining = mg_data.limit - mg_data.taken
                    if int(remaining) > 0:
                        flash("Insufficient referrals", "warning")
                        return redirect("/exchange")
                    if remaining <= 0:
                        user_data.balance = user_data.balance + float(mg_coins) / 2
                        user_data.mg_coins = user_data.mg_coins - float(mg_coins)
                        db.session.commit()
                        mg_data.taken = mg_data.taken - mg_data.limit
                        #mg_data.taken = mg_data.taken + abs(remaining)
                        mg_data.limit = 0
                        db.session.commit()
                        profit_data_check = profit_loss.query.order_by(profit_loss.id.desc()).first()
                        profit_data = profit_loss(transactions='MGCoins Exchanged',amount=float(mg_coins) / 2,mid=0.0,
                                                  top=0.0,debit=float(mg_coins) / 2,credit=0.0,total=float(mg_coins) / 2,
                                                  balance=(float(profit_data_check.balance) - float(mg_coins) / 2))
                        db.session.add(profit_data)
                        db.session.commit()
                        flash("MG Coins has been exchanged", "success")
                        message = user_message_center(user_id=user_data.id, entry='MG Coins Exchange has been successfull',
                                                      category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                        trans = transactions(user_id=user_data.id, transaction="Exchange MG Coins", amount=float(mg_coins) / 2,
                                             category='success')
                        db.session.add(message)
                        db.session.add(trans)
                        db.session.commit()
                        return redirect("/exchange")
                return render_template('exchange.html', title='Exchange | R&R Mutual grow', mg=user_data,refer=refer_show)
    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")


@payment.route("/bal_transfer",methods=['POST','GET'])
def bal_transfer():
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html', title='Maintainance')
        else:
            if 'user' in session:
                if request.method == 'POST':
                    email = request.form.get("email")
                    amount = request.form.get("amount")

                    user_bal = user_login.query.filter_by(username=session['user']).first()
                    if user_bal:
                        if float(amount) > user_bal.balance:
                            flash(" Insufficient balance","danger")
                            return redirect("/bal_transfer")
                        else:
                            data = user_login.query.filter_by(email=email).first()
                            if data:
                                user_bal.balance = user_bal.balance - float(amount)
                                data.balance = data.balance + float(amount)
                                db.session.commit()
                                message = user_message_center(user_id=user_bal.id, entry=amount +'Rs has been transferred to '+ data.firstname,
                                                         category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                message1 = user_message_center(user_id=data.id, entry=amount +'Rs has been recevied from '+user_bal.firstname,
                                                         category='success',time=datetime.datetime.now().strftime("%H:%M:%S"))
                                trans = transactions(user_id=user_bal.id,transaction="Amount transferred",amount=amount,category='danger')
                                trans2 = transactions(user_id=data.id, transaction="Amount received", amount=amount,category='success')
                                db.session.add(trans)
                                db.session.add(trans2)
                                db.session.add(message)
                                db.session.add(message1)
                                db.session.commit()
                                flash("Amount has been sent to the user","success")
                                return redirect("/bal_transfer")
                            else:
                                flash("User does not Exits","danger")
                                return redirect("/bal_transfer")
                    else:
                        flash("Enter the Email id","danger")
                        return redirect("/bal_transfer")
                return render_template('bal_transfer.html', title='profile | R&R Mutual grow')

    except:
        if 'user' in session:
            return redirect('/error')
        else:
            return redirect("/login")