from flask import Flask, render_template, request, session, redirect, url_for, flash, Blueprint

from Mutual_grow.dashboard.modules import adm_maintainance
from Mutual_grow.user.forms import RegistrationForm, refer_invite, RequestResetForm, ResetPasswordForm, profile_edit
from Mutual_grow.user.modules import user_login, referrals, redeemcodes, user_message_center, transactions
from Mutual_grow import db, bcrypt, app, mail


user_utils = Blueprint('user_utils', __name__)


@user_utils.route("/message_center",methods=['POST','GET'])
def u_message_center():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:

            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                data = user_message_center.query.filter_by(user_id=user_data.id).order_by(user_message_center.id.desc()).all()
                return render_template('message_center.html',title='Message Center | Mutual Grow',data=data)
            else:
                return redirect('/login')



@user_utils.route("/transaction",methods=['POST','GET'])
def transaction():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        try:
            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                data = transactions.query.filter_by(user_id=user_data.id).order_by(transactions.id.desc()).all()
                return render_template('transactions.html',title='Transactions | Mutual Grow',data=data)
            else:
                return redirect('/login')
        except:
            if 'user' in session:
                return redirect('/error')
            else:
                return redirect("/login")


# user leaderboard function
@user_utils.route("/leaderboard")
def leaderboard():
    data = adm_maintainance.query.first()
    if data.active == 'true':
        return render_template('maintenance.html', title='Maintainance')
    else:
        try:
            if 'user' in session:
                first = user_login.query.order_by((user_login.total_earn).desc()).all()[0:1]
                second = user_login.query.order_by((user_login.total_earn).desc()).all()[1:2]
                third = user_login.query.order_by((user_login.total_earn).desc()).all()[2:3]
                data1 = db.session.query(user_login).order_by((user_login.total_earn).desc()).all()[4:50]
                third7 = user_login.query.order_by((user_login.total_earn).desc()).all()[3:20]
                data = user_login.query.all()
                return render_template('leaderboard.html', title='Leaderboard | R&R Mutual grow', first=first, second=second,
                                   third=third,data1=data1,data=data,third7=third7)
            else:
                return redirect('/login')
        except:
            if 'user' in session:
                return redirect('/error')
            else:
                return redirect("/login")


@user_utils.route("/error")
def error():
    return render_template('maintain.html')