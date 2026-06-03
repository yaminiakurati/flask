from flask import Flask,request,jsonify #gets all methods from those ,handle http methods -request, conversion of string to json obj vice versa-jsonify,
#id are stored as json obj , 
from flask_sqlalchemy import SQLAlchemy 
from flasgger import Swagger
app=Flask(__name__) #utilize all dependencies in flask app
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///student.db' 
app.config['SQLALCHEMY_TRACK_MODIFICATION']=False

db=SQLAlchemy(app) # getting db
swagger=Swagger(app) # getting swagger
class Student(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100))
    department =db.Column(db.String(10))

with app.app_context():
    db.create_all();

@app.route('/') # you are going to land on home page
def welcome():
    return 'Welcome to Flask app!'

@app.route('/postdata',methods=['POST'])  #dd data
def postData():
    data=request.json #data passed by the user is stored in data variable
    new_student=Student(name=data['name'],department=data['department'])
    db.session.add(new_student)
    db.session.commit()
    return jsonify({"message":"Student Added Successfully"}),201 # converts the result into json

@app.route('/updatedata/<int:id>',methods=['PUT']) # update
def updateData(id): #updating the iteem based on id
    student=Student.query.get(id)
    if not student:
        return jsonify({"Message":"User not found"},404)
    data=request.json

    student.name=data.get('name',student.name)
    student.department=data.get('department',student.department)

    db.session.commit() #UPDATED
    return jsonify({"Message":"data updated"}) 


@app.route('/getalldata',methods=['GET']) #to fetch data
def getalldata():
    students=Student.query.all()
    result=[]
    for student in students: #to print all the  items in students
        result.append(
            {
                "id":student.id,
                "name":student.name,
                "department":student.department
            }
        )
    return jsonify(result)

@app.route('/deletedata/<int:id>',methods=['DELETE'])
def deletedata(id):
    student=Student.query.get(id)
    if not student:
        return jsonify({"Message":"Student not found"}),404

    db.session.delete(student)
    db.session.commit()
    return jsonify({"Message":"Data successfully deleted"}),200

#if __name__="safe": it will execute only if u want to execute it
##app.run(debug=True) run it and degug=true (automatically it will update the changes)
 # in real time development there is different fronte, backend , no matter abt frontend it is used to test the api-postman 
#without frontend also we can implement our api 

#@app.route('/abc')
#def student():
#     return{
#         "student":[
#             {"id":1,"name":"manu"},
#             {"id":2,"name":"renu"}
#         ]  
#     }
# app.run(host='0.0.0.0',port=5000,debug=True)
app.run(debug=True)