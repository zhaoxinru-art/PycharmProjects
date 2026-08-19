# from flask import Flask, render_template
# from flask_bootstrap import Bootstrap5
# import pymysql
#
# # pymysql.install_as_MySQLdb()
#
# app = Flask(__name__)
#
# bootstrap = Bootstrap5(app)
#
# @app.route('/')
# def index():
#     return render_template('index.html')
#
#
# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_bootstrap import Bootstrap5
import pymysql

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:root@localhost/bit'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'your_secret_key'

bootstrap = Bootstrap5(app)
db = SQLAlchemy(app)

@app.route('/')
def dashboard():
    stats = {
        'users': 1250,
        'sales': 3560,
        'revenue': 89240,
        'avg':6190
    }
    return render_template('dashboard.html', stats=stats)

if __name__ == '__main__':
    app.run(debug=True)