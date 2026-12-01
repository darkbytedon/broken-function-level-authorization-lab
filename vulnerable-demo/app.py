from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for fictional training accounts.
created_users = []


@app.route("/")
def home():
    return "Intentional local BFLA demonstration."


@app.post("/api/admin/create-user")
def create_user():

    # INTENTIONAL BFLA VULNERABILITY:
    # No authentication or administrative authorization check.

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    username = data.get("username")

    if not isinstance(username, str) or not username.strip():
        return jsonify({"error": "Valid username required"}), 400

    new_user = {
        "username": username.strip(),
        "role": "user"
    }

    created_users.append(new_user)

    return jsonify({
        "message": "User created",
        "user": new_user
    }), 201


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5002,
        debug=False
    )
