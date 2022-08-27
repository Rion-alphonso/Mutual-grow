from Mutual_grow import db
from datetime import datetime




class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(500), nullable=False)
    category = db.Column(db.String(50), nullable=False, default='local')
    image = db.Column(db.String(500), nullable=False, default ='default.jpg')

    def __repr__(self):
        return f"Post('{self.username}'"

class notifications(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    msg = db.Column(db.String(500), nullable=False)
    link = db.Column(db.String(50), nullable=False)
    record = db.Column(db.Integer, nullable=False)


class profit_loss(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    transactions = db.Column(db.String(500), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    mid = db.Column(db.Float, nullable=True)
    top = db.Column(db.Float, nullable=True)
    debit = db.Column(db.Float, nullable=True)
    credit = db.Column(db.Float, nullable=True)
    total = db.Column(db.Float, nullable=True)
    balance = db.Column(db.Float, nullable=False)

class adm_maintainance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    active = db.Column(db.String(50), nullable=False)

class adm_mail_config(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(500), nullable=False)
    key = db.Column(db.String(500), nullable=False)