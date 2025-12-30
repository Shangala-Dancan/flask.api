#import the flask module
from flask import *

# create a flask based application 
app = Flask(__name__)

#  by use of decorator we can map a function to  a given url
@app.route("/api/home")
def home():
    return jsonify({"message":"welcome to home API"})

#endpoints to fetch products 

@app.route("/api/product")
def product():
    return jsonify({"Message":"Welcome to products API"})
# endpoints to fetch about
@app.route("/api/about")
def about():
    return jsonify({"Message":"Welcome to About API"})

# end points to fetch contact us

@app.route("/api/contact")
def contact():
    return jsonify({"Message":"Welcome to contact API"})


#below is an endpoint that utilize POST

@app.route("/api/calc",methods=["POST"])
def calc():
    number1=request.form["number1"]
    number2=request.form["number2"]

    sum=int(number1) + float(number2)
    return jsonify({"Answer =" : sum})


# create a oute that is able to calculate the area of a rectangle

@app.route("/api/area",methods=["POST"])
def area():
    length=request.form["length"]
    width=request.form["width"]

    area_of_rectangle=int(length)*int(width)
    return jsonify({"Area of a rectangle =":area_of_rectangle})

























# run your application
app.run(debug=True)