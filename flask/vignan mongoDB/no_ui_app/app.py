from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
import config

app = Flask(__name__)
# MongoDB connection
client = MongoClient(config.MONGO_URI)
db = client[config.DB_NAME]
collection = db[config.COLLECTION_NAME]

@app.route('/students', methods=['POST'])
def create_student():
    data = request.json
    if not data.get('name') or not data.get('age'):
        return jsonify({"error": "Name and age are required fields"}), 400
    
    result = collection.insert_one(data)
    return jsonify({
                    "message": "Student created successfully",
                    "_id": str(result.inserted_id)
                    }), 201

@app.route('/students', methods=['GET'])
def get_students():
    students = list(collection.find())
    for student in students:
        student['_id'] = str(student['_id'])
    return jsonify(students), 200


if __name__ == '__main__':
    app.run(debug=True)