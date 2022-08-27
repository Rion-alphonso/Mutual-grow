import secrets
import string
from flask_mail import Message
from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow import bcrypt,db,mail,params,app,smtp_config
from Mutual_grow.utils.modules import Contact
from Mutual_grow.payment.modules import user_payments
from Mutual_grow.user.modules import user_login,referrals

dash_user = Blueprint('dash_user', __name__)


# dashboard all user record ->user main page
@dash_user.route("/admin_users",methods=['GET', 'POST'])
def admin_users():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.order_by(user_login.id.desc()).all()
        refer = referrals.query.all()
        if request.method == 'POST':
            search = request.form.get('search')
            adm_search_bar(search)
            return redirect('/adm_search_res/'+ search)
        return render_template('dashboard/user_details.html',sup=sup, title='Admin | Dashboard',user=user_data)
    else:
        return redirect("/admin_login")


# delete user --> option
@dash_user.route("/adm_user_ban/<int:user>",methods=['GET','POST'])
def adm_user_ban(user):
    if ('admin' in session):
        user_data = user_login.query.filter_by(id=user).first()
        data = referrals.query.filter_by(user_id=user_data.id).first()
        db.session.delete(user_data)
        db.session.delete(data)
        db.session.commit()
        return redirect('/admin_users')
    else:
        return redirect("/admin_login")

# mail particular user --> option
@dash_user.route("/user_mail/<int:id>", methods=['GET', 'POST'])
def user_mail(id):
    if ('admin' in session):
        check_dis = 'disabled'
        user_data = user_login.query.filter_by(id=id).first()
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        if request.method == 'POST':
            name = user_data.firstname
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
                              body="Dear Customer "  + str(name)  + "\n" + str(msg)+ "\n" + "Thanks & Reguards" + "\n" + "R&R Mutual Grow"
                              )
            return redirect("/admin_users")
        return render_template("dashboard/reply_users.html",sup=sup, user=user_data,data=user_data ,title='User | Admin',
                               disabled=check_dis)
    else:
        return redirect("/admin_login")



# view perticular user data --> option
@dash_user.route("/adm_user_view/<int:user>",methods=['GET','POST'])
def adm_user_view(user):
    if ('admin' in session):
        user_data = user_login.query.filter_by(id=user).first()
        refer = referrals.query.filter_by(user_id=user).first()
        top_sub1 = referrals.query.filter_by(sub2=user).all()
        mid_sub2 = referrals.query.filter_by(sub1=user).all()
        if request.method == 'POST':
            search = request.form.get('search')
            adm_search_bar(search)
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/user_view.html",top=top_sub1,mid=mid_sub2, user=user_data,refer=refer)
    else:
        return redirect("/admin_login")


@dash_user.route("/main_refer/<int:user>",methods=['GET','POST'])
def main_refer(user):
    if ('admin' in session):
        user_data = user_login.query.filter_by(id=user).first()
        refer = referrals.query.filter_by(user_id=user).first()
        top_sub1 = referrals.query.filter_by(sub2=user).all()
        if request.method == 'POST':
            search = request.form.get('search')
            adm_search_bar(search)
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/refer_structure.html", main=top_sub1, user=user_data,refer=refer)
    else:
        return redirect("/admin_login")

@dash_user.route("/sub_refer/<int:user>",methods=['GET','POST'])
def sub_refer(user):
    if ('admin' in session):
        user_data = user_login.query.filter_by(id=user).first()
        refer = referrals.query.filter_by(user_id=user).first()
        mid_sub2 = referrals.query.filter_by(sub1=user).all()
        if request.method == 'POST':
            search = request.form.get('search')
            adm_search_bar(search)
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/refer_structure2.html",sub=mid_sub2, user=user_data,refer=refer)
    else:
        return redirect("/admin_login")

# admin can add users directly from dashboard -->admin rights
@dash_user.route("/adm_add_user",methods=['GET','POST'])
def adm_add_user():
    if ('admin' in session):
        check_dis = 'disabled'
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.all()
        if request.method == 'POST':
                firstname = request.form.get('fname')
                lastname = request.form.get('lname')
                username = request.form.get('username')
                email = request.form.get('email')
                phone = request.form.get('phone')
                password = request.form.get('password')
                total_earn = request.form.get('total_earn')
                hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

                user = user_login.query.filter_by(email=email).first()
                data = user_login.query.filter_by(username=username).first()
                if user:
                    flash('User email is already exists','warning')
                    if data:
                        flash('User username is already exists', 'warning')
                        return redirect("/adm_add_user")
                    return redirect("/adm_add_user")
                elif data:
                    flash('User username is already exists','warning')
                    return redirect("/adm_add_user")
                else:
                    user_reg_data = user_login(firstname=firstname,lastname=lastname,email=email,
                        phone=phone,username=username,total_earn=total_earn,password=hashed_password)
                    db.session.add(user_reg_data)
                    db.session.commit()
        return render_template("dashboard/add_user.html",sup=sup,user_data=user_data,title="User | Admin",
                               disabled=check_dis)
    else:
        return redirect("/admin_login")


@dash_user.route("/adm_user_manipulation",methods=['GET','POST'])
def adm_user_manipulation():
    if ('admin' in session):
        check_dis = 'disabled'
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.all()
        return render_template("dashboard/manipulation.html", sup=sup, user=user_data, title="User | Admin",
                           disabled=check_dis)

@dash_user.route("/adm_user_manipulation/<int:id>",methods=['GET','POST'])
def adm_user_manipulation1(id):
    if ('admin' in session):
        check_dis = 'disabled'
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.filter_by(id=id).first()
        if request.method == 'POST':
            total_earn = request.form.get('total_earn')
            user_data.total_earn = total_earn
            db.session.commit()
        return render_template("dashboard/user_manipulation.html", sup=sup, user_data=user_data, title="User | Admin",
                           disabled=check_dis)

# for viewing all the referrels by the user
@dash_user.route("/adm_referrels",methods=['GET','POST'])
def adm_referrels():
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = user_login.query.all()
        refer = referrals.query.all()
        if request.method == 'POST':
            search = request.form.get('search')
            adm_search_bar(search)
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/referral.html", sup=sup,user_data=user_data,refer=refer,title="Referrals | Admin")
    else:
            return redirect("/admin_login")


@dash_user.route("/mail_sender",methods=['GET','POST'])
def mail_sender():
    subject = 'WELCOME TO OUR COMMUNITY'
    send_mail_flask([params['gmail-user']],subject,'mail/welcome.html')
    return render_template("mail/welcome.html",username="Robin",refer="OXT483K8")

def send_mail_flask(to,subject,template,**kwargs):
    msg = Message(subject='subject',sender='email@ofTheSender.com', recipients=to)
    #msg.body = render_template('template.txt', **kwargs)
    msg.html = render_template('mail/welcome.html',username="Robin",refer="OXT483K8")
    mail.send(msg)


@dash_user.route("/notification",methods=['GET','POST'])
def notification():
    sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
    if request.method == 'POST':
        search = request.form.get('search')
        return redirect('/adm_search_res/' + search)
    return render_template("dashboard/notification.html", sup=sup,username="Robin", refer="OXT483K8")


@dash_user.route("/adm_search_res/<string:search>",methods=['GET','POST'])
def adm_search_bar(search):
    check_dis = 'disabled'
    if request.method == 'POST':
        search = request.form.get('search')
        return redirect('/adm_search_res/' + search)
    try:
        check_data = 'false'
        search_res = user_login.query.filter_by(id=int(search)).all()
        if search_res:
            search_data = search_res
            return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis)

        else:
            check_data = 'false'
            search_res2 = user_login.query.filter_by(username=search).all()
            search_res3 = user_login.query.filter_by(firstname=search).all()
            search_res4 = user_login.query.filter_by(referral_code=search).all()
            search_pay = user_payments.query.filter_by(order_id=search).all()

            if search_res2:
                search_data = search_res2
                print(search_data)
                return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis,title='search | Dashboard')
            elif search_res3:
                search_data = search_res3
                print(search_data)
                return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis,title='search | Dashboard')
            elif search_pay:
                search_data = search_pay
                check_data = 'true'
                print(search_data)
                return render_template('dashboard/search.html', search_data=search_data,check_data=check_data,disabled=check_dis,title='search | Dashboard')
            else:
                search_data = 'false'
                print(search_data)
                return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis,title='search | Dashboard')
        return render_template('dashboard/search.html',title='search | Dashboard')
    except:
        search_res2 = user_login.query.filter_by(username=search).all()
        search_res3 = user_login.query.filter_by(firstname=search).all()
        search_pay = user_payments.query.filter_by(order_id=search).all()

        if search_res2:
            search_data = search_res2
            print(search_data)
            return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis,title='search | Dashboard')
        elif search_res3:
            search_data = search_res3
            print(search_data)
            return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis,title='search | Dashboard')
        elif search_pay:
            search_data = search_pay
            check_data = 'true'
            print(search_data)
            return render_template('dashboard/search.html', search_data=search_data,check_data=check_data,disabled=check_dis,title='search | Dashboard')
        else:
            search_data = 'false'
            print(search_data)
            return render_template('dashboard/search.html', search_data=search_data,disabled=check_dis,title='search | Dashboard')
    return render_template('dashboard/search.html',title='search | Dashboard')

