# Flask – Interview-Ready Code Snippets

from flask import Flask, request, jsonify
app = Flask(__name__)

# --- Route + JSON ---
@app.route("/api/users", methods=["GET", "POST"])
def users():
    if request.method == "POST":
        data = request.get_json()
        return jsonify({"id": 1, **data}), 201
    return jsonify([{"id": 1, "name": "John"}])

# --- Error handling ---
@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Not found"}), 404

# --- Request validation ---
from flask import abort
@app.route("/api/users/<int:user_id>")
def get_user(user_id):
    user = db.get(user_id)
    if not user:
        abort(404)
    return jsonify(user)
