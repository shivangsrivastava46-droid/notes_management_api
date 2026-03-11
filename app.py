from flask import Flask, request, jsonify
from config import Config
from models import db, User, Note
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import bcrypt

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)
jwt = JWTManager(app)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return "Notes API running"
@app.route("/register", methods=["POST"])
def register():

    data = request.json

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Missing fields"}), 400

    hashed = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())

    user = User(username=username, password=hashed)

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User registered"}), 201

@app.route("/login", methods=["POST"])
def login():

    data = request.json

    user = User.query.filter_by(username=data.get("username")).first()

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    if not bcrypt.checkpw(data["password"].encode("utf-8"), user.password):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=str(user.id))

    return jsonify({"access_token": token})

@app.route("/notes", methods=["POST"])
@jwt_required()
def create_note():

    user_id = get_jwt_identity()

    data = request.json

    note = Note(
        title=data["title"],
        content=data["content"],
        user_id=user_id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({"message": "Note created"}), 201

@app.route("/notes", methods=["GET"])
@jwt_required()
def get_notes():

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if user.role == "admin":
        notes = Note.query.all()
    else:
        notes = Note.query.filter_by(user_id=user_id).all()

    result = []

    for note in notes:
        result.append({
            "id": note.id,
            "title": note.title,
            "content": note.content,
            "created_at": note.created_at
        })

    return jsonify(result)
@app.route("/notes/<int:id>", methods=["PUT"])
@jwt_required()
def update_note(id):

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    note = Note.query.get_or_404(id)

    if note.user_id != user_id and user.role != "admin":
        return jsonify({"error": "Forbidden"}), 403

    data = request.json

    note.title = data.get("title", note.title)
    note.content = data.get("content", note.content)

    db.session.commit()

    return jsonify({"message": "Note updated"})
@app.route("/notes/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_note(id):

    user_id = int(get_jwt_identity())

    user = User.query.get(user_id)

    note = Note.query.get_or_404(id)

    if note.user_id != user_id and user.role != "admin":
        return jsonify({"error": "Forbidden"}), 403

    db.session.delete(note)
    db.session.commit()

    return jsonify({"message": "Note deleted"})
if __name__ == "__main__":
    app.run(debug=True)
