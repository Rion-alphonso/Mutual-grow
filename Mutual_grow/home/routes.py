from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow.user.modules import user_login, referrals
from Mutual_grow.dashboard.modules import adm_maintainance

Home = Blueprint('Home', __name__)

""" Main route from here the webpage will be displayed"""


@Home.route("/")
@Home.route("/home")
def home():
    #DAYS = 30

    #cutoff = (dt.date.today() - dt.timedelta(days=DAYS)).strftime('%Y-%m-%d')
    #user_payments.query.filter_by(date= cutoff).delete()
   # if user_payments.date < datetime.date.today() - datetime.timedelta(minutes=43200):
    try:
        data = adm_maintainance.query.first()
        if data.active == 'true':
            return render_template('maintenance.html',title='Maintainance')
        else:
            if 'user' in session:
                user_data = user_login.query.filter_by(username=session['user']).first()
                refer = referrals.query.filter_by(user_id=user_data.id).first()
                return render_template('index.html', user_data=user_data, refer=refer)
            else:
                return redirect('/login')
    except:
        return redirect('/login')
