from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow import bcrypt,db,mail,params
from Mutual_grow.dashboard.modules import Admin, notifications, profit_loss
from Mutual_grow.user.modules import user_login, referrals, redeemcodes, user_message_center, transactions,active_codes
from Mutual_grow.utils.modules import Contact
import json
from Mutual_grow.payment.modules import user_payments, payment_links, withdraw, users_mgcoins
from Mutual_grow.dashboard.modules import Admin,adm_maintainance,adm_mail_config
from Mutual_grow.utils.modules import Contact
dash = Blueprint('dash', __name__)

with open('Mutual_grow/config.json', 'r') as c:
    params = json.load(c)["params"]

# admin login page
@dash.route("/admin_login",methods=['GET', 'POST'])
def admin_login():
    if ('admin' in session):
        return redirect("/admin_home")

    else:
        if request.method == "POST":
            username = request.form.get('username')
            password = request.form.get('password')
            login = Admin.query.filter_by(username=username).first()

            if login and bcrypt.check_password_hash(login.password, password):
                session['admin'] = login.username
                return redirect('/admin_home')
            else:
                flash('Email id or Password does not exists', 'danger')
                return redirect('/admin_login')
        return render_template('dashboard/login.html', title='Login | Admin_dashboard')


# admin main page
@dash.route("/admin_home",methods=['GET', 'POST'])
def admin_home():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.order_by((user_login.balance).desc()).all()[0:9]
        refer = len(referrals.query.all())
        users_count = len(user_login.query.order_by((user_login.balance).desc()).all())
        payment_count = len(user_payments.query.all())
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template('dashboard/index.html', user_data=user_data,sup=sup,payment_count=payment_count,
                               title='Home | Dashboard',refer=refer,users_count=users_count)
    else:
        return redirect("/admin_login")


# admin logout 
@dash.route("/admin_logout")
def logout():
    session.pop('admin')
    return redirect("/admin_login")


#admin profile
@dash.route("/adm_profile",methods=['GET','POST'])
def adm_prfile():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.first()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/profile_adm.html", user_data=user_data,sup=sup, title='Profile | Dashboard')
    else:
            return redirect("/admin_login")


@dash.route("/root",methods=['GET','POST'])
def root_adm():
    if ('root' in session):
        user = Admin.query.all()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/super.html",title='Super_Admin | Dashboard',user=user)
    else:
        return redirect('/root_login')

@dash.route('/root_login',methods=['POST','GET'])
def root_login():
    if request.method == "POST":
        username = request.form.get('username')
        password = request.form.get('password')
        login = Admin.query.filter_by(username=username).first()
        if login.category == 'root':
            if login and bcrypt.check_password_hash(login.password, password):
                session['root'] = login.username
                return redirect('/root')
            else:
                flash('Email id or Password does not exists', 'danger')
                return redirect('/root_login')
        else:
            flash('Ooops Your not a root User!')
    return render_template('dashboard/login.html',title='Super_Login | Dashboard')


@dash.route('/adm_add',methods=['POST','GET'])
def add_adm():
    if ('root' in session):
        check_dis = 'disabled'
        if request.method =='POST':
            username = request.form.get('username')
            password = request.form.get('password')
            hash_password = bcrypt.generate_password_hash(password).decode('utf-8')
            data = Admin(username=username,password=hash_password)
            db.session.add(data)
            db.session.commit()
        return render_template('dashboard/add_adm.html',title='Admin | Dashboard',disabled=check_dis)
    else:
        return redirect('/root_login')


@dash.route('/adm_promote/<int:id>',methods=['POST','GET'])
def adm_promte(id):
    if 'root' in session:
        data = Admin.query.filter_by(id=id).first()
        data.category = 'root'
        db.session.commit()
        return redirect('/root')
    else:
        return redirect('/root_login')


@dash.route("/root_logout")
def root_logout():
    session.pop('root')
    return redirect("/admin_home")


@dash.route("/maintainance",methods=['POST','GET'])
def admin_maintainance():
    if 'root' in session:
        data = adm_maintainance.query.first()
        check_dis = 'disabled'
        if request.method == 'POST':
            cmd = request.form.get('cmd')
            print(data)
            if cmd == params['cmd_activate']:
                data.active = 'true'
                db.session.commit()
                flash('maintainance Mode is activated!','success')
                return redirect("/maintainance")
            elif cmd == params['cmd_deactivate']:
                data.active = 'false'
                db.session.commit()
                flash('maintainance Mode is deactivated!', 'danger')
                return redirect("/maintainance")
            else:
                data.active='false'
                db.session.commit()
                flash('maintainance Mode is deactivated!', 'danger')

        return render_template('dashboard/adm_maintain.html',title='Maintainance | Dashboard',status=data.active,
                               disabled=check_dis)
    else:
        return redirect('/root_login')

@dash.route('/adm_clear_data',methods=['GET','POST'])
def adm_clear_data():
    if 'root' in session:
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template('dashboard/clear_data.html',title='Root | Dashboard')
    else:
        return redirect('/root_login')


@dash.route('/root_adm/<string:data>',methods=['POST','GET'])
def root_clear_data(data):
    if 'root' in session:
        user_dt1 = referrals.query.all()
        user_dt2 = user_login.query.all()
        user_dt3 = user_payments.query.all()
        user_dt4 = notifications.query.all()
        user_dt5 = profit_loss.query.all()
        user_dt6 = withdraw.query.all()
        user_dt7 = users_mgcoins.query.all()
        user_dt8 = Contact.query.all()
        user_dt9 = transactions.query.all()
        user_dt10 = user_message_center.query.all()
        user_dt11 = active_codes.query.all()
        if data == 'everything':
            for user_data in user_dt1:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt3:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt4:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt5:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt6:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt7:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt8:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt9:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt10:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt2:
                db.session.delete(user_data)
                db.session.commit()
            for user_data in user_dt11:
                db.session.delete(user_data)
                db.session.commit()
            pro_data = profit_loss(transactions='test',mid=0,top=0,debit=0,credit=0,amount=0,total=0,balance=0)
            db.session.add(pro_data)
            db.session.commit()
            flash('All the data has been cleared!','success')
        elif data == 'user_data':
            for user_data in user_dt1:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
            for user_data in user_dt2:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'refers':
            for user_data in user_dt1:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_payments':
            for user_data in user_dt3:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_notifications':
            for user_data in user_dt4:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_transactions':
            for user_data in user_dt9:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
                return redirect('/adm_clear_data')
        elif data == 'user_message_center':
            for user_data in user_dt10:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_mgcoins':
            for user_data in user_dt7:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_withdraw':
            for user_data in user_dt6:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_profit':
            for user_data in user_dt5:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        elif data == 'user_contact':
            for user_data in user_dt8:
                db.session.delete(user_data)
                db.session.commit()
                flash('All the data has been cleared!', 'success')
        else:
            flash('Something went wrong','danger')
        return redirect('/adm_clear_data')
    else:
        return redirect('/root_login')

'''
@dash.route('/adm_add-mail')
def adm_mail():
    email = 'rionalphonso24@gmail.com'
    key = 'tpiskesdipiwenei'
    hash_email = bcrypt.generate_password_hash(email).decode('utf-8')
    hash_key = bcrypt.generate_password_hash(key).decode('utf-8')
    check_mail = adm_mail_config(email=hash_email,key=hash_key)
    db.session.add(check_mail)
    db.session.commit()
    return ("<h1>sucess</h1>")
    '''
