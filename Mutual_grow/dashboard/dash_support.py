from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow import db, mail, params, smtp_config,app
from Mutual_grow.utils.modules import Contact
from Mutual_grow.user.modules import user_login


dash_sup = Blueprint('dash_sup', __name__)


# dashboard support main page
@dash_sup.route("/adm_support",methods=['GET','POST'])
def adm_support():
    if ('admin' in session):
        user_data = Contact.query.order_by(Contact.id.desc()).all()
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/' + search)
        return render_template("dashboard/suport.html", user=user_data, sup=sup, title='Support | Admin')
    else:
            return redirect("/admin_login")


# view particular record --> option
@dash_sup.route("/adm_support_view/<int:id>",methods=['GET','POST'])
def adm_support_view(id):
    if ('admin' in session):
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data0 = Contact.query.filter_by(id=id).all()
        user_data = Contact.query.filter_by(id=id).first()
        if request.method == 'POST':
            search = request.form.get('search')
            return redirect('/adm_search_res/'+ search)
        return render_template("dashboard/support_view.html",sup=sup, user=user_data, title='Support | Admin')
    else:
            return redirect("/admin_login")


# mail particular user -->option
@dash_sup.route("/support_mail/<int:id>", methods=['GET', 'POST'])
def support_mail(id):
    if ('admin' in session):
        check_dis = 'disabled'
        sup = Contact.query.order_by(Contact.id.desc()).all()[0:5]
        user_data = Contact.query.filter_by(id=id).first()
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
                              body="Dear Customer" + " " + name + "," + "\n" + msg + "\n" + "Thanks & Reguards " + "\n" + "R&R Mutual Grow"
                              )
            return redirect("/adm_support")
        return render_template("dashboard/reply_users.html", sup=sup,user=user_data, data=data, title='Support | Admin',
                               disabled=check_dis)
    else:
        return redirect("/admin_login")


# delete particular request record --> option
@dash_sup.route("/support_delete/<int:id>", methods=['GET', 'POST'])
def support_delete(id):
    if ('admin' in session):
        pay_data = Contact.query.filter_by(id=id).first()
        db.session.delete(pay_data)
        db.session.commit()
        return redirect('/adm_support')
    else:
        return redirect("/admin_login")
