from flask import Flask,render_template,redirect,url_for,request
import sqlite3 as sql
import mysql.connector
from flask_sqlalchemy import SQLAlchemy 
app=Flask(__name__)

   

#normal route create:----------

# @app.route("/")
# @app.route("/home")
# def home():
#     return "<h1>welcome to home page</h1>"
#     # return render_template("home.html")

# @app.route("/contact")
# def contact():
#      return "<h1>welcome to contact page </h1>"
#     # return render_template("contact.html") 

# @app.route("/account")
# def account():
#     return "<h1>welcome to account page </h1>"  

# @app.route("/account/card")
# def card():
#     return "<h1>welcome to card page</h1>"

# @app.route("/variable")
# def call():
#     name="john"
#     return render_template("call.html",name=name)
    

    


# Redirect Module:-------------

# @app.route("/login/<name>/<int:age>")
# def login(name,age):
#     return f"The User Name is {name},And The Age is {age}"
#     if age>18:
#         return redirect("/account")
#     else:
#         return "<h2>Login Failed</h2>"
#         return redirect("/")

# Url_for() Module:--------

# @app.route("/register")
# def register():
#     return render_template("register.html")
    
# @app.route("/login/<name>/<age>")
# def login(name,age):
#     if int(age)>=18:
#         return redirect(url_for("home"))
#     else:
#         return redirect("/register")

#url Building:---------

# @app.route("/admin/<name>")
# def admin(name):
#     return f"<h2>Welcome {name} to Admin page</h2>"
# @app.route("/user")
# def user():
#     return "<h2>Welcome To User page</h2>"
# @app.route("/manager/<name>")
# def manager(name):
#     return f"Welcome {name} Manager"
# @app.route("/tl")
# def tl():
#     return "<h2>Welcome To Admin page</h2>"

# @app.route("/input/<roll>/<name>")
# def input(roll,name):
#     if roll=="admin":
#         return redirect(url_for("admin",name=name))
#     elif roll=="user":
#         return redirect(url_for("user",name=name))
#     elif roll=="manager":
#         return redirect(url_for("manager",name=name))
#     elif roll=="tl":
#         return redirect(url_for("tl",name=name))
#     else:
#         return "<h2>Enter Valid Name</h2>"


# #control flow:---------------

# @app.route("/flow")
# def flow():
#     new={
#      "1":{
#        "name":"Arul",
#         "age":24,
#         "mark":80,
        
#     },
#     "2":{
#         "name":"John",
#         "age":25,
#         "mark":90,
#     }
# }
#     student={
#          "1":{
#             "tamil":80,
#             "english":70,
#             "maths":60,
#             "social":80,
#             "science":80,
#     }
# }
#     return render_template("flow_control.html",new=new,student=student)

# @app.route("/base")
# def base():
#     return render_template("base.html")
# @app.route("/contact")
# def contact():
#     return render_template("contact.html")
# @app.route("/aboutus")
# def aboutus():
#     return render_template("aboutus.html")
# @app.route("/accounts")
# def accounts():
#     return render_template("accounts.html")
        
         
# #forms&form validation:--------------

# # @app.route("/")
# # def form():
# #     return render_template("login.html")
# # @app.route("/login",method=["post"])
# # # @app.route("/register",method=["post"])
# # # def register():
# # def login():
# #     name=form.request[""]
# #     password=form.request["user"]
# #     return render_template("register.html")

# # Python File:


# @app.route("/")
# @app.route("/hi")
# def form():
#     # return render_template("reg.html")
#     return render_template("/login.html")

# wtf form:-------

# @app.route("/login")
# def register():
#     name=request.form["username"] #Error
#     password=request.form.get #None
#     confirm_password=request.form.get("c_psw")
    # email=request.form.get("email")
    
#     if not name or not password or not confirm_password or not email:
#         return "❌ All Values are Required"
#     if len(name)<=3:
#         return "❌ Your Name must be 3 characters"
#     if len(password)<=3:
#         return "❌ The Password is must be 4 values"
#     if password!=confirm_password:
#         return "❌ The Password is mismatch"
#     if "@" not in email or "." not in email:
#         return "❌ Enter Valid Email"





##names,clr,sqlit database link:-

# @app.route("/")
# def homes():
#     return render_template("login.html")

# @app.route("/home",methods=["post"])
# def home():
#     name=request.form.get("username")
#     password=request.form.get("password")
    
#     conn=sql.connect("students_db.db")
#     cur=conn.cursor()
#     cur.row_factory=sql.Row
#     cur.execute("insert into students(Name,Password) values(?,?)",(name,password))
#     cur.execute("select * from students ")
#     row=cur.fetchall()
#     conn.commit()
#     conn.close()
#     return render_template("index.html",row=row)


#     return render_template("login.html",name=name,password=password,confirm_password=confirm_password)
# @app.route("/end")
# def end():
#     return render_template("home.html")

# ---


# link in a mysql python create a table queries:-

# @app.route("/")
# def home():
#     return "<h3>Wellcome</h3>"

# @app.route("/create")
# def create_table():
#     conn=mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="root",
#         database="batch"
#     )
#     cur=conn.cursor()
#     cur.execute("create table if not exists students(Id int primary key auto_increment,Name text,Age int)")
#     conn.commit()
#     conn.close()
#     return "table create successfully"

#  SQLAlchemy :-----------------

# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db' #Give The location of the database
# import os
# basedir = os.path.abspath(os.path.dirname(__file__))
# db_path = os.path.join(basedir, "mydata.db")
# app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # disabling the warnings

# db=SQLAlchemy(app) 

# #Initialize the table and column here
# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String)
#     email = db.Column(db.String)

# #create the table and column here
# with app.app_context():
#     db.create_all()
    
#     #insert the data here
#     user = User(name="John",email="abelnancy1122@gmail.com") 
#     db.session.add(user)#add  the data to table
#     db.session.commit()#save the data to table
#     #This is for confirmation messgae
#     print("Table created and user add successfully...")






if __name__=="__main__":
    # app.run()
    app.run(debug=True)
    # app.run(host='0.0.0.0',port=9000)

