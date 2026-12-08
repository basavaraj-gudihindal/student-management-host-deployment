
import os
import pymysql
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "studentcicd"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "student_cicd"),
    "cursorclass": pymysql.cursors.DictCursor
}


def get_db_connection():
    return pymysql.connect(**DB_CONFIG)


# Check backend and database health
@app.route("/health", methods=["GET"])
def health():
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
        connection.close()

        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200

    except pymysql.MySQLError as error:
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(error)
        }), 500


# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, name, email, course, created_at "
                "FROM students ORDER BY id DESC"
            )
            students = cursor.fetchall()

        connection.close()
        return jsonify(students), 200

    except pymysql.MySQLError as error:
        return jsonify({"error": str(error)}), 500


# Add a new student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}

    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    course = data.get("course", "").strip()

    if not name or not email or not course:
        return jsonify({
            "error": "Name, email and course are required"
        }), 400

    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO students (name, email, course) "
                "VALUES (%s, %s, %s)",
                (name, email, course)
            )
            student_id = cursor.lastrowid

        connection.commit()
        connection.close()

        return jsonify({
            "message": "Student added successfully",
            "id": student_id
        }), 201

    except pymysql.MySQLError as error:
        return jsonify({"error": str(error)}), 500


# Delete a student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    try:
        connection = get_db_connection()

        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM students WHERE id = %s",
                (student_id,)
            )
            deleted = cursor.rowcount

        connection.commit()
        connection.close()

        if deleted == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({
            "message": "Student deleted successfully"
        }), 200

    except pymysql.MySQLError as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
