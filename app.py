from flask import *

import pymysql

# initialize the app
app=Flask(__name__)

@app.route("/api/signup",methods=["POST"])
def signup():
    # request user inputs
    username=request.form["username"]
    email=request.form["email"]
    password=request.form["password"]
    phone=request.form["phone"]

# create a connection to mysql
    connection=pymysql.connect(host="localhost",user="root",password="",database="paa_sokogarden_lance")


    # create a cursor
    cursor=connection.cursor()

    # sql statement to insert the users
    sql="insert into users(username,email,pa6ssword,phone)values(%s,%s,%s,%s)"

    # prepare data
    data=(username,email,password,phone)

    # execute or run
    cursor.execute(sql,data)

    # commit/save
    connection.commit()

    # return a response
    return jsonify({"messgae":"Thank you for joining"})

# create signin api
# create the route
@app.route("/api/signin",methods=["POST"])
def signin():
    # request user input
    email=request.form["email"]
    password=request.form["password"]


    # create a connection
    connection=pymysql.connect(host="localhost",user="root",password="",database="paa_sokogarden_lance")
    
    # create cursor
    cursor=connection.cursor(pymysql.cursors.DictCursor)

    # sql statement to select

    sql="select * from users where email=%s and password=%s"

    # prepare data
    data=(email,password)

    # execute/run
    cursor.execute(sql,data)

    # response
    if cursor.rowcount==0:
        return jsonify({"message":"Login failed"})
    else:
        user=cursor.fetchone()
        user.pop("password",None)
        return jsonify({"message":"Log in success","user":user})












































# run the app
app.run(debug=True)