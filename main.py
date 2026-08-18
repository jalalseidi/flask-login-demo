from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField
from wtforms.validators import DataRequired, Email, Length
from flask_bootstrap import Bootstrap5
import os
from dotenv import load_dotenv

load_dotenv()


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")
bootstrap = Bootstrap5(app)

class LoginForm(FlaskForm):
    email = StringField("Email", render_kw={"size": 30}, validators=[DataRequired(), Email()])
    password = PasswordField("Password", render_kw={"size": 30}, validators=[DataRequired(), Length(min=8)])
    submit = SubmitField("Log In")
@app.route("/")
def home():
    return render_template('index.html')
@app.route("/login", methods=["GET", "POST"])
def login():
    login_form = LoginForm()
    if login_form.validate_on_submit():
        email = login_form.email.data
        password = login_form.password.data
        if email == os.environ.get("DEMO_EMAIL") and password == os.environ.get("DEME_PASSWORD"):
            return render_template("success.html")
        else:
            return render_template("denied.html")
    return render_template('login.html', form=login_form)





if __name__ == '__main__':
    app.run(debug=True)
