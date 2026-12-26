import os
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
    "DATABASE_URL",
    "postgresql+psycopg://connectuser:connectpass@localhost:5432/connectdb"
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Database Model
class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(255), nullable=False)


# Home route
@app.route("/")
def home():
    return "Hello! CI/CD Pipeline is working."


# Health check
@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Backend connected successfully!"
    })


# Save message
@app.route("/api/messages", methods=["POST"])
def add_message():
    data = request.get_json(silent=True) or {}
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Message cannot be empty"}), 400

    if len(content) > 255:
        return jsonify({"error": "Message is too long"}), 400

    message = Message(content=content)

    db.session.add(message)
    db.session.commit()

    return jsonify({
        "id": message.id,
        "content": message.content
    }), 201


# Retrieve messages
@app.route("/api/messages", methods=["GET"])
def get_messages():
    messages = Message.query.order_by(Message.id.desc()).all()

    return jsonify([
        {
            "id": message.id,
            "content": message.content
        }
        for message in messages
    ])


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5000)
