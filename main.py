from flask import Flask
from public import public
from admin import admin
from doctor import doctor
from user import user
from pharmacy import pharmacy

import smtplib      
from email.mime.text import MIMEText
from flask_mail import Mail

app=Flask(__name__)


mail=Mail(app)
app.config['MAIL_SERVER']='smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USERNAME'] = 'shemi96sven@gmail.com'
app.config['MAIL_PASSWORD'] = 'kqvj lqto fwqk aktk'
app.config['MAIL_USE_TLS'] = False
app.config['MAIL_USE_SSL'] = True
app.secret_key="value"
app.register_blueprint(public)
app.register_blueprint(admin)
app.register_blueprint(doctor)
app.register_blueprint(user)
app.register_blueprint(pharmacy)
app.run(debug=True,port=5160)
