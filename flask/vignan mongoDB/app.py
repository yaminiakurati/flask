# Home route redirects to /ui or shows a welcome message
from flask import Flask, request, jsonify, render_template
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['vignan_db']
collection = db['items']

@app.route('/')
def home():
    return '<h2>Welcome to Vignan MongoDB Flask API</h2><p>Visit <a href="/ui">/ui</a> for the web interface.</p>'

# Create (Insert)
@app.route('/items', methods=['POST'])
def create_item():
    data = request.json
    result = collection.insert_one(data)
    return jsonify({'_id': str(result.inserted_id)}), 201

# Read (Get all)
@app.route('/items', methods=['GET'])
def get_items():
    items = list(collection.find())
    for item in items:
        item['_id'] = str(item['_id'])
    return jsonify(items)

# Read (Get by ID)
@app.route('/items/<item_id>', methods=['GET'])
def get_item(item_id):
    item = collection.find_one({'_id': ObjectId(item_id)})
    if item:
        item['_id'] = str(item['_id'])
        return jsonify(item)
    return jsonify({'error': 'Item not found'}), 404

# Update
@app.route('/items/<item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.json
    result = collection.update_one({'_id': ObjectId(item_id)}, {'$set': data})
    if result.matched_count:
        return jsonify({'message': 'Item updated'})
    return jsonify({'error': 'Item not found'}), 404

# Delete
@app.route('/items/<item_id>', methods=['DELETE'])
def delete_item(item_id):
    result = collection.delete_one({'_id': ObjectId(item_id)})
    if result.deleted_count:
        return jsonify({'message': 'Item deleted'})
    return jsonify({'error': 'Item not found'}), 404

@app.route('/ui')
def ui():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)

