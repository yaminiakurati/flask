
# Vignan MongoDB Flask CRUD API

This project provides a simple Flask API connected to MongoDB for performing CRUD operations, along with a basic web UI to interact with the database.

---

## Features
- RESTful API endpoints for Create, Read, Update, and Delete operations
- Simple web interface to explore and interact with the API
- MongoDB integration for persistent data storage

---

## Requirements
- Python 3.x
- Flask
- pymongo
- MongoDB running locally (default: mongodb://localhost:27017/)

---

## Setup Instructions
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Ensure MongoDB is running** on your machine (default connection: `mongodb://localhost:27017/`).
3. **Start the Flask app:**
   ```bash
   python app.py
   ```
4. **Open your browser and go to:**
   - [http://localhost:5000/ui](http://localhost:5000/ui) — for the web UI
   - [http://localhost:5000/](http://localhost:5000/) — for a welcome page

---

## Using the Web UI (`/ui`)

The web UI provides forms for all CRUD operations. Here’s how to use each:

### 1. Create (Insert) an Item
- Enter item data as JSON in the **Create Item (JSON)** box. Example:
  ```json
  {"name": "Sample Item", "description": "Test item"}
  ```
- Click **Create**. The result will show the new item’s ID.

### 2. Read (Get All Items)
- Click **Get All Items**. All items in the database will be listed below.

### 3. Read (Get Item by ID)
- Enter the item’s ID (from the database) in the **Get Item by ID** field.
- Click **Get**. The item’s details will be shown.

### 4. Update an Item
- Enter the item’s ID in the **Update Item by ID** field.
- Enter the updated data as JSON in the **Update Data (JSON)** box. Example:
  ```json
  {"name": "Updated Name"}
  ```
- Click **Update**. The result will confirm if the update was successful.

### 5. Delete an Item
- Enter the item’s ID in the **Delete Item by ID** field.
- Click **Delete**. The result will confirm if the item was deleted.

---

## Using the API Endpoints (with curl or Postman)

### Postman Setup
1. Open Postman.
2. Create a new request.
3. Set the request method and URL.
4. For `POST` and `PUT`, open the **Body** tab and choose **raw** + **JSON**.
5. Add header:
   - `Content-Type: application/json`
6. Send the request and inspect the response.

### 1. Create (Insert)
- Method: `POST`
- URL: `http://localhost:5000/items`
- Body (raw JSON):
```json
{
  "name": "Sample Item",
  "description": "Test item"
}
```

### 2. Read (Get All)
- Method: `GET`
- URL: `http://localhost:5000/items`

### 3. Read (Get by ID)
- Method: `GET`
- URL: `http://localhost:5000/items/<item_id>`
- Replace `<item_id>` with the actual MongoDB document ID returned from create.

### 4. Update
- Method: `PUT`
- URL: `http://localhost:5000/items/<item_id>`
- Body (raw JSON):
```json
{
  "name": "Updated Name"
}
```

### 5. Delete
- Method: `DELETE`
- URL: `http://localhost:5000/items/<item_id>`
- Replace `<item_id>` with the actual MongoDB document ID.

---

## Troubleshooting
- Make sure MongoDB is running locally and accessible.
- If you get a 404 at `/`, go to `/ui` for the web interface.
- If you see errors in Postman, verify that:
  - The request method is correct (`POST`, `GET`, `PUT`, `DELETE`).
  - `Content-Type: application/json` is set for `POST` and `PUT` requests.
  - The request body is valid JSON.
  - The `item_id` is the exact ID returned by the API.
- For any issues, check the terminal running the Flask app for error messages.

---

## Example Item JSON
```json
{
  "name": "Sample Item",
  "description": "This is a test item."
}