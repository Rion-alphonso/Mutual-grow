from Mutual_grow import db
from datetime import datetime,date,time
now = datetime.now()



class user_payments(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    username = db.Column(db.String(25), nullable=False)
    order_id = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    subscription = db.Column(db.String(25), nullable=False)
    status = db.Column(db.String(25), nullable=False,default="pending")
    time = db.Column(db.String(75), nullable=False,default=now.strftime("%H:%M:%S"))
    date = db.Column(db.String(75), nullable=False, default=date.today())
    


    def __repr__(self):
        return f"Post('{self.username}', '{self.date}', '{self.time}')"


class withdraw(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    tax_amount = db.Column(db.Float, nullable=False)
    upi_id = db.Column(db.String(50), nullable=True)
    phone = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(25), nullable=False)
    time = db.Column(db.String(75), nullable=False, default=now.strftime("%H:%M:%S"))
    date = db.Column(db.String(75), nullable=False, default=date.today())


    def __repr__(self):
        return f"Post('{self.amount}', '{self.date}', '{self.time}')"


class payment_links(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    links = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"Post('{self.id}', '{self.links}', '{self.category}')"


class users_mgcoins(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    taken = db.Column(db.Integer, nullable=False, default=0)
    limit = db.Column(db.Integer, nullable=False, default=0)