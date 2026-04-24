from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory database
students = []

# Home route


@app.route('/')
def home():
    return {"message": "API Running on Render"}

# CREATE student
@app.route('/students', methods=['POST'])
def add_student():
    data = request.json
    students.append(data)
    return jsonify({"message": "Student added", "students": students})

# READ all students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

# UPDATE student
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    if id < len(students):
        students[id] = request.json
        return jsonify({"message": "Updated", "students": students})
    return jsonify({"error": "Student not found"})

# DELETE student
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    if id < len(students):
        students.pop(id)
        return jsonify({"message": "Deleted", "students": students})
    return jsonify({"error": "Student not found"})

if __name__ == '__main__':
    app.run(debug=True)