from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from Mutual_grow import bcrypt,db,mail,params
from Mutual_grow.user.modules import user_login, referrals, redeemcodes
from Mutual_grow.payment.modules import user_payments,payment_links

admin_pay_links = Blueprint('admim_pay_links', __name__)

@admin_pay_links.route("/adm_payment_links1",methods=["GET","POST"])
def adm_pay_links1():
    if ('admin' in session):
        if request.method == "POST":
            link1 = request.form.get('link1')
            link2 = request.form.get('link2')
            link3 = request.form.get('link3')
            link4 = request.form.get('link4')
            link5 = request.form.get('link5')
            link6 = request.form.get('link6')
            link7 = request.form.get('link7')
            link8 = request.form.get('link8')
            link9 = request.form.get('link9')
            link10 = request.form.get('link10')
            if link1:
                data = payment_links(links=link1,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link2:
                data = payment_links(links=link2,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link3:
                data = payment_links(links=link3,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link4:
                data = payment_links(links=link4,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link5:
                data = payment_links(links=link5,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link6:
                data = payment_links(links=link6,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link7:
                data = payment_links(links=link7,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link8:
                data = payment_links(links=link8,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link9:
                data = payment_links(links=link9,category="sub10")
                db.session.add(data)
                db.session.commit()
            if link10:
                data = payment_links(links=link10,category="sub10")
                db.session.add(data)
                db.session.commit()
            return redirect("/adm_payment_links1")

        return render_template("dashboard/adm_payment_links.html", category="Ten Rupees Payemnt Links",title='Payment | Dashboard')
    else:
        return redirect("/admin_login")


@admin_pay_links.route("/adm_payment_links2",methods=["GET","POST"])
def adm_pay_links2():
    if ('admin' in session):
        if request.method == "POST":
            link1 = request.form.get('link1')
            link2 = request.form.get('link2')
            link3 = request.form.get('link3')
            link4 = request.form.get('link4')
            link5 = request.form.get('link5')
            link6 = request.form.get('link6')
            link7 = request.form.get('link7')
            link8 = request.form.get('link8')
            link9 = request.form.get('link9')
            link10 = request.form.get('link10')
            if link1:
                data = payment_links(links=link1,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link2:
                data = payment_links(links=link2,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link3:
                data = payment_links(links=link3,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link4:
                data = payment_links(links=link4,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link5:
                data = payment_links(links=link5,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link6:
                data = payment_links(links=link6,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link7:
                data = payment_links(links=link7,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link8:
                data = payment_links(links=link8,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link9:
                data = payment_links(links=link9,category="sub30")
                db.session.add(data)
                db.session.commit()
            if link10:
                data = payment_links(links=link10,category="sub30")
                db.session.add(data)
                db.session.commit()
            return redirect("/adm_payment_links1")

        return render_template("dashboard/adm_payment_links.html", category="Thirty Rupees Payemnt Links",title='Payment | Dashboard')
    else:
        return redirect("/admin_login")


@admin_pay_links.route("/adm_payment_links3",methods=["GET","POST"])
def adm_pay_links3():
    if ('admin' in session):
        if request.method == "POST":
            link1 = request.form.get('link1')
            link2 = request.form.get('link2')
            link3 = request.form.get('link3')
            link4 = request.form.get('link4')
            link5 = request.form.get('link5')
            link6 = request.form.get('link6')
            link7 = request.form.get('link7')
            link8 = request.form.get('link8')
            link9 = request.form.get('link9')
            link10 = request.form.get('link10')
            if link1:
                data = payment_links(links=link1,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link2:
                data = payment_links(links=link2,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link3:
                data = payment_links(links=link3,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link4:
                data = payment_links(links=link4,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link5:
                data = payment_links(links=link5,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link6:
                data = payment_links(links=link6,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link7:
                data = payment_links(links=link7,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link8:
                data = payment_links(links=link8,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link9:
                data = payment_links(links=link9,category="sub100")
                db.session.add(data)
                db.session.commit()
            if link10:
                data = payment_links(links=link10,category="sub100")
                db.session.add(data)
                db.session.commit()
            return redirect("/adm_payment_links1")

        return render_template("dashboard/adm_payment_links.html", category="Hundred Rupees Payemnt Links",title='Payment | Dashboard')
    else:
        return redirect("/admin_login")


@admin_pay_links.route("/adm_payment_links4",methods=["GET","POST"])
def adm_pay_links4():
    if ('admin' in session):
        if request.method == "POST":
            link1 = request.form.get('link1')
            link2 = request.form.get('link2')
            link3 = request.form.get('link3')
            link4 = request.form.get('link4')
            link5 = request.form.get('link5')
            link6 = request.form.get('link6')
            link7 = request.form.get('link7')
            link8 = request.form.get('link8')
            link9 = request.form.get('link9')
            link10 = request.form.get('link10')
            if link1:
                data = payment_links(links=link1,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link2:
                data = payment_links(links=link2,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link3:
                data = payment_links(links=link3,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link4:
                data = payment_links(links=link4,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link5:
                data = payment_links(links=link5,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link6:
                data = payment_links(links=link6,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link7:
                data = payment_links(links=link7,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link8:
                data = payment_links(links=link8,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link9:
                data = payment_links(links=link9,category="sub250")
                db.session.add(data)
                db.session.commit()
            if link10:
                data = payment_links(links=link10,category="sub250")
                db.session.add(data)
                db.session.commit()
            return redirect("/adm_payment_links4")

        return render_template("dashboard/adm_payment_links.html", category="Two hundred and fifty Payemnt Links",title='Payment | Dashboard')
    else:
        return redirect("/admin_login")


@admin_pay_links.route("/adm_payment_links5",methods=["GET","POST"])
def adm_pay_links5():
    if ('admin' in session):
        if request.method == "POST":
            link1 = request.form.get('link1')
            link2 = request.form.get('link2')
            link3 = request.form.get('link3')
            link4 = request.form.get('link4')
            link5 = request.form.get('link5')
            link6 = request.form.get('link6')
            link7 = request.form.get('link7')
            link8 = request.form.get('link8')
            link9 = request.form.get('link9')
            link10 = request.form.get('link10')
            if link1:
                data = payment_links(links=link1,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link2:
                data = payment_links(links=link2,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link3:
                data = payment_links(links=link3,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link4:
                data = payment_links(links=link4,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link5:
                data = payment_links(links=link5,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link6:
                data = payment_links(links=link6,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link7:
                data = payment_links(links=link7,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link8:
                data = payment_links(links=link8,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link9:
                data = payment_links(links=link9,category="sub500")
                db.session.add(data)
                db.session.commit()
            if link10:
                data = payment_links(links=link10,category="sub500")
                db.session.add(data)
                db.session.commit()
            return redirect("/adm_payment_links5")

        return render_template("dashboard/adm_payment_links.html", category="Five hundred Rupees Payemnt Links",title='Payment | Dashboard')
    else:
        return redirect("/admin_login")


@admin_pay_links.route("/adm_payment_links6",methods=["GET","POST"])
def adm_pay_links6():
    if ('admin' in session):
        if request.method == "POST":
            link1 = request.form.get('link1')
            link2 = request.form.get('link2')
            link3 = request.form.get('link3')
            link4 = request.form.get('link4')
            link5 = request.form.get('link5')
            link6 = request.form.get('link6')
            link7 = request.form.get('link7')
            link8 = request.form.get('link8')
            link9 = request.form.get('link9')
            link10 = request.form.get('link10')
            if link1:
                data = payment_links(links=link1,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link2:
                data = payment_links(links=link2,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link3:
                data = payment_links(links=link3,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link4:
                data = payment_links(links=link4,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link5:
                data = payment_links(links=link5,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link6:
                data = payment_links(links=link6,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link7:
                data = payment_links(links=link7,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link8:
                data = payment_links(links=link8,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link9:
                data = payment_links(links=link9,category="sub1000")
                db.session.add(data)
                db.session.commit()
            if link10:
                data = payment_links(links=link10,category="sub1000")
                db.session.add(data)
                db.session.commit()
            return redirect("/adm_payment_links6")

        return render_template("dashboard/adm_payment_links.html", category="Thousand Rupees Payemnt Links",title='Payment | Dashboard')
    else:
        return redirect("/admin_login")


