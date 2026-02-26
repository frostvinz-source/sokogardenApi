from flask import *

# initialize flask
app=Flask(__name__)

# create a route/end point
@app.route("/api/home")
def home():
    return jsonify({"Message":"Welcome to home API"})

# create a route for products

@app.route("/api/product")
def product():
    return jsonify({"message":"Welcome to products API"})

# create a route for services
@app.route("/api/service")
def service():
    return jsonify({"message":"Welcome to services API"})

#post method
 
@app.route("/api/calc",methods=["POST"])
def calc():
    # request user input
    num1=request.form["num1"]
    num2=request.form["num2"]

    sum= int(num1)+int(num2)

    return jsonify({"Answer":sum})

@app.route("/api/multi",methods=["POST"])
def multi():
    num1=request.form["num1"]
    num2=request.form["num2"]

    multi=int(num1)*int(num2)

    return jsonify({"answer":multi})

@app.route("/api/message")
def message():
        return jsonify({"message":"Welcome to modcom"})
















app.run(debug=True)