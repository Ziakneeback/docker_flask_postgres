import os

import psycopg2
from flask import Flask, jsonify, request
from psycopg2.extras import RealDictCursor


app = Flask(__name__)


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "postgres"),
        database=os.getenv("POSTGRES_DB", "flask_db"),
        user=os.getenv("POSTGRES_USER", "flask_user"),
        password=os.getenv("POSTGRES_PASSWORD", "flask_password"),
        port=os.getenv("POSTGRES_PORT", "5432"),
    )


@app.get("/health")
def health_check():
    return jsonify({"status": "ok", "message": "Flask API is running"})


@app.get("/users")
def get_users():
    with get_db_connection() as connection:
        with connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute("SELECT id, name, email, created_at FROM users ORDER BY id;")
            users = cursor.fetchall()

    return jsonify(users)


@app.post("/users")
def create_user():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return jsonify({"error": "Both 'name' and 'email' are required"}), 400

    try:
        with get_db_connection() as connection:
            with connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(
                    """
                    INSERT INTO users (name, email)
                    VALUES (%s, %s)
                    RETURNING id, name, email, created_at;
                    """,
                    (name, email),
                )
                new_user = cursor.fetchone()
                connection.commit()

        return jsonify(new_user), 201
    except psycopg2.errors.UniqueViolation:
        return jsonify({"error": "A user with this email already exists"}), 409


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", "5000")))
