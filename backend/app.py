from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

# In-memory storage for behavior logs (replace with DB in future)
behavior_logs = []


@app.route("/api/log_behavior", methods=["POST"])
def log_behavior():
    data = request.get_json()
    # Validate required fields
    required = ["behavior_type", "measurement_type"]
    if not all(field in data for field in required):
        return jsonify({"success": False, "error": "Missing required field(s)"}), 400
    behavior = {
        "id": len(behavior_logs) + 1,
        "behavior_type": data["behavior_type"],
        "measurement_type": data["measurement_type"],
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "notes": data.get("notes", ""),
    }
    behavior_logs.append(behavior)
    return jsonify({"success": True, "id": behavior["id"]}), 201


@app.route("/api/get_behaviors", methods=["GET"])
def get_behaviors():
    return jsonify({"behaviors": behavior_logs}), 200


@app.route("/api/edit_behavior/<int:behavior_id>", methods=["PUT"])
def edit_behavior(behavior_id):
    data = request.get_json()
    for behavior in behavior_logs:
        if behavior["id"] == behavior_id:
            behavior["behavior_type"] = data.get(
                "behavior_type", behavior["behavior_type"]
            )
            behavior["measurement_type"] = data.get(
                "measurement_type", behavior["measurement_type"]
            )
            behavior["notes"] = data.get("notes", behavior["notes"])
            return jsonify({"success": True}), 200
    return jsonify({"success": False, "error": "Behavior not found"}), 404


@app.route("/api/delete_behavior/<int:behavior_id>", methods=["DELETE"])
def delete_behavior(behavior_id):
    global behavior_logs
    behavior_logs = [b for b in behavior_logs if b["id"] != behavior_id]
    return jsonify({"success": True}), 200


@app.route("/api/clear_session", methods=["POST"])
def clear_session():
    global behavior_logs
    behavior_logs = []
    return jsonify({"success": True}), 200


if __name__ == "__main__":
    app.run(debug=True)
