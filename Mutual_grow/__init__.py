from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail
import json
from datetime import timedelta
from flask_bcrypt import Bcrypt

with open('Mutual_grow/config.json', 'r') as c:
    params = json.load(c)["params"]
app = Flask(__name__)
bcrypt = Bcrypt(app)  # Main Module for Encrypting Data
app.config['SECRET_KEY'] = "super-secret-key"
# app.config['PERMANENT_SESSION_LIFETIME'] =  True
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mutualgrow.db'  # Database Connection code
db = SQLAlchemy(app)  # db is database variable

'''app.config.update(
        ,
        MAIL_PORT='465',
        MAIL_USE_SSL=True,
        MAIL_USERNAME=params['gmail-user'],
        MAIL_PASSWORD=params['gmail-password']
    )
mail = Mail(app)'''


def smtp_config(smtp=1):
    config_data = params
    if smtp not in {1, 2}:
        raise ValueError("smtp can only be 1 or 2")
    if smtp == 2:
        MAIL_USERNAME = config_data['MAIL_USERNAME'][1]
        MAIL_PASSWORD = config_data['MAIL_PASSWORD'][1]
    else:
        MAIL_USERNAME = config_data['MAIL_USERNAME'][0]
        MAIL_PASSWORD = config_data['MAIL_PASSWORD'][0]
    MAIL_SERVER='smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    return [MAIL_USERNAME, MAIL_PASSWORD, MAIL_SERVER, MAIL_PORT, MAIL_USE_TLS]


mail = Mail()

from Mutual_grow.home.routes import Home
from Mutual_grow.user.routes import user
from Mutual_grow.blogs.routes import posts
from Mutual_grow.utils.routes import utils
from Mutual_grow.dashboard.routes import dash
from Mutual_grow.dashboard.dash_payment import dash_pay
from Mutual_grow.dashboard.dash_support import dash_sup
from Mutual_grow.dashboard.dash_withdraw import dash_widraw
from Mutual_grow.dashboard.dash_user import dash_user
from Mutual_grow.payment.routes import payment
from Mutual_grow.user.user_utils import user_utils
from Mutual_grow.user.reset import reset
from Mutual_grow.user.pyuser_refers import pyuser_refer
from Mutual_grow.dashboard.admin_pay_links import admin_pay_links
from Mutual_grow.dashboard.dash_utils import dash_utils
from Mutual_grow.user.redeem import redeem

app.register_blueprint(user)
app.register_blueprint(Home)
app.register_blueprint(posts)
app.register_blueprint(utils)
app.register_blueprint(dash)
app.register_blueprint(dash_widraw)
app.register_blueprint(dash_sup)
app.register_blueprint(dash_user)
app.register_blueprint(dash_pay)
app.register_blueprint(payment)
app.register_blueprint(user_utils)
app.register_blueprint(reset)
app.register_blueprint(pyuser_refer)
app.register_blueprint(admin_pay_links)
app.register_blueprint(dash_utils)
app.register_blueprint(redeem)
