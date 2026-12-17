
from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "task": "Learn Kubernetes", "completed": False},
    {"id": 2, "task": "Learn Docker", "completed": False}
]

@app.route("/")
def home():
    return jsonify({
        "application": "DevOps Task Manager",
        "version": "v1",
        "message": "Application is running successfully"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    if not data or "task" not in data:
        return jsonify({"error": "Task name is required"}), 400

    new_task = {
        "id": len(tasks) + 1,
        "task": data["task"],
        "completed": False
    }

    tasks.append(new_task)

    return jsonify(new_task), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

