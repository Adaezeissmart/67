from flask import*
from flask_mail import*
from random import*

app = Flask(__name__)

app.config["MAIL_SERVER"] = 'smtp.gmail.com'
app.config["MAIL_PORT"] = 456
app.config["MAIL_USERNAME"] = "67lirilrilarila@gmail.com"
app.config["MAIL.PASSWORD"] = "tungsahur"
app.config["MAIL_USE_TLS"] = False
app.config["MAIL_USE_SSL"] = True
mail = Mail(app)

otp = randint(000000,000000)

@app.route("/verify", methods = ["POST"])

def verify():
    email = request.form["email"]
    msg = Message('OTP',sender = 'test@gmail.com', recipients = [email])
    msg.body = str(otp)
    mail.send(msg)
    return render_template('page.htm')

@app.route('/validate', methods =["POST"])
def validate():
    user_otp = request.form["otp"]
    if otp == int("user_otp"):
        return "<h3> Email verification successfull</h3>"
    else:
        return "<h3>LIES Verication ISN'T right</h3>"
    

@app.route('/')
def index():
        return render_template('index.html')
    
app.run(host='0.0.0.0', port=8080)