from flask import Flask,render_template,request,redirect
from flask_mail import Mail,Message
import sqlite3 as sql

app2=Flask(__name__)


# maill create nomal format:------------

# # app2 mail conguration
# app2.config['MAIL_SERVER']='smtp.gmail.com'
# app2.config['MAIL_PORT']=587
# app2.config['MAIL_USERNAME']='abelnancy1122@gmail.com'
# app2.config['MAIL_PASSWORD']='muudmjsgherwahb'
# app2.config['MAIL_USER_TLS']=True



# # muu dmjs gher wahb

# # instantiate the mail class
# mail=Mail(app2)

# @app2.route("/send",methods=['GET','POST'])
# def sendmail():
#     if request.method=='POST':
#         get_mail_id=request.form.get("from_mail")
#         get_info=request.form.get("to_mail")

#         msg=Message("subject",sender=get_mail_id,recipients=[get_info])
#         msg.body='haii this is the email send by using flask web application'

#         mail.send(msg)


#         return "mail send....!"
    
#     return render_template('email.html')

# if __name__=="__main__":
#         app2.run(debug=True)


# chatgpt email create:-----------------------

# from flask import Flask, render_template, request
# import smtplib
# from email.mime.text import MIMEText

# app = Flask(__name__)

# @app.route('/')
# def form():
#     return render_template('email.html')

# @app.route('/send', methods=['POST'])
# def send():
#     sender_email = request.form['sender']
#     password = request.form['password']
#     receiver_email = request.form['to']
#     subject = request.form['subject']
#     body = request.form['message']

#     # Create the email message
#     msg = MIMEText(body)
#     msg['Subject'] = subject
#     msg['From'] = sender_email
#     msg['To'] = receiver_email

#     # Connect to Gmail SMTP and send the email
#     server = smtplib.SMTP("smtp.gmail.com", 587)
#     server.starttls()
#     server.login(sender_email, password)
#     server.send_message(msg)
#     server.quit()

#     return "✅ Email sent successfully!"

# if __name__ == "__main__":
#     app.run(debug=True)


# today task not complete 6/8/25,page create add user,edit add.delete


# app2.py

# @app2.route("/")
# def layout():
#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from user")
#     data=cur.fetchall()
#     con.commit()
#     return render_template("layout_sql.html",datas=data)


# @app2.route("/get")
# def get():
#     return render_template("add_user.html")
    
    
# @app2.route("/add",methods=["POST"])
# def add():
#     if request.method=='POST':
#         name=request.form.get("username")
#         email=request.form.get("email")
    
#         con=sql.connect("stu.db")
#         con.row_factory=sql.Row
#         cur=con.cursor()
#         cur.execute("insert into user(username,email) values(?,?)",(name,email))
#         con.commit()
    # con.close()
    # return render_template("layout_sql.html")
    # return redirect("/")

# @app2.route("/edit",methods=["POST"])
# def edit():
#     if request.method=='POST':
#         name=request.form.get("username")
#         email=request.form.get("email")

#         con=sql.connect("student_db.db")
#         con.row_factory=sql.row
#         cur=con.cursor()
#         cur.execute("")
#         con.commit()
#         return redirect

@app2.route("/")
def layout():
    con=sql.connect("student_db.db")
    con.row_factory=sql.Row
    cur=con.cursor()
    cur.execute("select * from student")
    data=cur.fetchall()
    con.commit()
    return render_template("layout_sql.html",data=data)


@app2.route("/get")
def get():
    return render_template("add_user.html")
    
    
@app2.route("/add",methods=["POST"])
def add():
    if request.method=='POST':
        name=request.form.get("name")
        email=request.form.get("email")
    
        con=sql.connect("student_db.db")
        con.row_factory=sql.Row
        cur=con.cursor()
        cur.execute("insert into student(name,email)values(?,?)",(name,email))
        con.commit()
        # con.close()
        # return render_template("layout_sql.html")
        return redirect("/")
    
@app2.route("/getedit/<id>",methods=["POST","GET"])
def getedit(id):
    # name=request.form.get("name")
    # email=request.form.get("email")

    con=sql.connect("student_db.db")
    con.row_factory=sql.Row
    cur=con.cursor()
    cur.execute("select * from student where uid=?",(id,))
    data=cur.fetchone()
    con.commit()
    return render_template("getedit.html",datas=data)
    
@app2.route("/update/<id>",methods=["POST" , "GET"])
def update(id):
    name=request.form.get("name")
    email=request.form.get("email")

    con=sql.connect("student_db.db")
    con.row_factory=sql.Row
    cur=con.cursor()
    cur.execute("UPDATE STUDENT SET name=? ,email=? where uid=?",(name,email,id))
    con.commit()

    return redirect("/")

@app2.route("/delete/<id>")
def delete(id):
    name=request.form.get("name")
    email=request.form.get("email")

    con=sql.connect("student_12.db")
    con.row_factory=sql.Row
    cur=con.cursor()
    cur.execute("DELETE FROM STUDENTSS where uid=?",(id,))
    con.commit()

    return redirect("/") 
#    
#--------------------

# @app2.route("/")
# def layout():
#     con=sql.connect("student_12.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from student")
#     data=cur.fetchall()
#     con.commit()
#     return render_template("layout_sql.html",data=data)


# @app2.route("/get")
# def get():
#     return render_template("add_user.html")
    
    
# @app2.route("/add",methods=["POST"])
# def add():
#     if request.method=='POST':
#         name=request.form.get("name")
#         email=request.form.get("email")
    
#         con=sql.connect("student_db.db")
#         con.row_factory=sql.Row
#         cur=con.cursor()
#         cur.execute("insert into student(name,email)values(?,?)",(name,email))
#         con.commit()
#         # con.close()
#         # return render_template("layout_sql.html")
#         return redirect("/")
    
# @app2.route("/getedit/<id>",methods=["POST","GET"])
# def getedit(id):
#     # name=request.form.get("name")
#     # email=request.form.get("email")

#     con=sql.connect("student_12.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("select * from studentss where uid=?",(id,))
#     data=cur.fetchone()
#     con.commit()
#     return render_template("getedit.html",datas=data)
    
# @app2.route("/update/<id>",methods=["POST" , "GET"])
# def update(id):
#     name=request.form.get("name")
#     email=request.form.get("email")

#     con=sql.connect("student_12.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("UPDATE STUDENT SET name=? ,email=? where uid=?",(name,email,id))
#     con.commit()

#     return redirect("/")

# @app2.route("/delete/<id>")
# def delete(id):
#     name=request.form.get("name")
#     email=request.form.get("email")

#     con=sql.connect("student_db.db")
#     con.row_factory=sql.Row
#     cur=con.cursor()
#     cur.execute("DELETE FROM STUDENT where uid=?",(id,))
#     con.commit()

#     return redirect("/")














###this is create a register and login form:--------------------

# @app2.route("/Register",methods=["GET","POST"])
# def Register():
#     return render_template("Register1.html")

# @app2.route("/login",methods=["GET","POST"])
# def login():
#     return render_template("login.html")

# @app2.route("/home",methods=["POST"])
# def home():
#     return "<h1> Welcome your successfully logged in </h1>"

if __name__=="__main__":
  app2.run(debug=True)
