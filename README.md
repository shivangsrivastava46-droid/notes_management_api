# Notes Management API

## Description

A backend API that allows authenticated users to create and manage personal notes.
Users can register, login, and perform CRUD operations on their notes.
The API enforces ownership and role-based access control.

---

## Technologies Used

* Python
* Flask
* Flask-SQLAlchemy
* Flask-JWT-Extended
* SQLite
* bcrypt

---

## Setup Instructions

### 1. Clone repository

git clone <repo_url>

cd notes_api

### 2. Create virtual environment

python -m venv venv

### 3. Activate environment

Windows:
venv\Scripts\activate

### 4. Install dependencies

pip install -r requirements.txt

### 5. Run server

python app.py

Server will start at:

http://127.0.0.1:5000

---

## API Endpoints

### Authentication

POST /register
POST /login

### Notes

POST /notes
GET /notes
PUT /notes/<id>
DELETE /notes/<id>

---

## Example Request

Create Note

POST /notes

Headers:
Authorization: Bearer TOKEN

Body:

{
"title": "Study",
"content": "Finish Flask project"
}

---

## Features

* User authentication with JWT
* Password hashing using bcrypt
* Role-based access control
* Users can access only their own notes
* Admin users can access all notes
* SQLite database
* RESTful API design
