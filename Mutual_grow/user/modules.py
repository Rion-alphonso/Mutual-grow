from Mutual_grow import db
from datetime import datetime,date,time
import datetime
now = datetime.datetime.now()
from datetime import datetime as dt
d = date.fromordinal(730920)
dt.now()


class user_login(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(20), nullable=False)
    lastname = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.Integer, nullable=True)
    username = db.Column(db.String(120), nullable=False)
    dob = db.Column(db.String(50), nullable=False)
    doj = db.Column(db.String(50), nullable=False, default=date.today())
    city = db.Column(db.String(50), nullable=False)
    country = db.Column(db.String(50), nullable=False)
    image_file = db.Column(db.String(500), default='default.jpg')
    referral_code = db.Column(db.String(20), nullable=True)
    password = db.Column(db.String(60), nullable=False)
    balance = db.Column(db.Float(20),default=0, nullable=False)
    total_earn = db.Column(db.Float(20), default=0, nullable=False)
    mg_coins = db.Column(db.Float(20),default=0, nullable=False)
    category = db.Column(db.String(60), default='false' ,nullable=True)
    subscription = db.Column(db.String(60), nullable=True)

# THIS def() WILL MAKE SURE WHAT YOU DECLARED IN SELF IT WILL DISPLAY ONLY WHEN YOU QUERY ALL

    def __repr__(self):
        return f"User('{self.firstname}', '{self.lastname}', '{self.email}', '{self.image_file}')"


class referrals(db.Model):
    user_id = db.Column(db.Integer, db.ForeignKey('user_login.id'), primary_key=True, nullable=False)
    username = db.Column(db.String(120), nullable=False)
    no_refers = db.Column(db.Integer, default=0, nullable=False)
    sub_refers = db.Column(db.Integer, default=0, nullable=True)
    success_refer = db.Column(db.Integer, default=0, nullable=False)
    sub1 = db.Column(db.String(20), nullable=True)
    sub2 = db.Column(db.String(20), nullable=True)
    total_earn = db.Column(db.Float(20), default=0, nullable=False)


class redeemcodes(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    redeemcode = db.Column(db.String, nullable=False)


class active_codes(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    redeemcode = db.Column(db.String, nullable=False)
    firstname = db.Column(db.String, nullable=False)
    lastname = db.Column(db.String, nullable=False)
    email = db.Column(db.String, nullable=False)
    phone = db.Column(db.String, nullable=False)
    feedback = db.Column(db.String, nullable=False)
    used = db.Column(db.String, nullable=False,default='no')


class user_message_center(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    category = db.Column(db.String(50), nullable=True)
    entry = db.Column(db.String(200), nullable=True)
    extra = db.Column(db.String(200), nullable=True)
    date = db.Column(db.String(50), nullable=False, default=date.today())
    time = db.Column(db.String(75), nullable=True)


class transactions(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    transaction = db.Column(db.String(500), nullable=True)
    amount = db.Column(db.String(200), nullable=True)
    category = db.Column(db.String(50), nullable=True)
    type = db.Column(db.String(50), nullable=True, default='rs')
    date = db.Column(db.String(50), nullable=False, default=date.today())
    time = db.Column(db.String(75), nullable=False, default=now.strftime("%H:%M:%S"))

