from flask import Flask, request, jsonify
app = Flask(__name__)
# Temporary student data
students = [
    {
        "id": 1,
        "name": "Priya",
        "department": "AIML"
    },
    {
        "id": 2,
        "name": "Rahul",
        "department": "CSE"
    }
]
# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Student REST API",
        "status": "API is running"
    })
# GET: Retrieve all students
@app.route("/api/students", methods=["GET"])
def get_students():
    return jsonify(students), 200
# POST: Add a new student
@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400
    name = data.get("name")
    department = data.get("department")
    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Valid name is required"}), 400
    if not isinstance(department, str) or not department.strip():
        return jsonify({"error": "Valid department is required"}), 400
    new_student = {
        "id": max((s["id"] for s in students), default=0) + 1,
        "name": name.strip(),
        "department": department.strip()
    }
    students.append(new_student)
    return jsonify({
        "message": "Student added successfully",
        "student": new_student
    }), 201
# PUT: Update a student
@app.route("/api/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400
    for student in students:
        if student["id"] == student_id:
            name = data.get("name", student["name"])
            department = data.get(
                "department", student["department"]
            )
            if not isinstance(name, str) or not name.strip():
                return jsonify({"error": "Valid name is required"}), 400
            if not isinstance(department, str) or not department.strip():
                return jsonify({"error": "Valid department is required"}), 400
            student["name"] = name.strip()
            student["department"] = department.strip()
            return jsonify({
                "message": "Student updated successfully",
                "student": student
            }), 200
    return jsonify({"error": "Student not found"}), 404
# DELETE: Delete a student
@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return jsonify({
                "message": "Student deleted successfully"
            }), 200
    return jsonify({"error": "Student not found"}), 404
# Health check
@app.route("/health")
def health():
    return jsonify({"status": "running"}), 200
if __name__ == "__main__":
    import os
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )