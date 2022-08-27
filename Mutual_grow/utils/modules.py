from Mutual_grow import db
from datetime import date


class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)
    phone = db.Column(db.Integer, nullable=False)
    subject = db.Column(db.String(75), nullable=False)
    msg = db.Column(db.String(75), nullable=False)
    date = db.Column(db.DateTime, nullable=False, default=date.today())
    email = db.Column(db.String(75), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user_login.id'), nullable=False)

    def __repr__(self):
        return f"Post('{self.name}', '{self.phone}', '{self.subject}', '{self.email}', '{self.msg}', '{self.date}')"


class feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fname = db.Column(db.String(55), nullable=True)
    gender = db.Column(db.String(50), nullable=True)
    agent = db.Column(db.String(50), nullable=True)
    feed = db.Column(db.String(5000), nullable=True)
    redeemcode = db.Column(db.String(50), nullable=True)

