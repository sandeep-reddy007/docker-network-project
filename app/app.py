#commented
from flask import Flask, jsonify
import pymysql
import os
import time

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "company"),
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/")
def home():
    return "Hello! Flask application is running through Docker Networking!"

@app.route("/db")
def database():
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT VERSION() AS version")
            result = cursor.fetchone()
        connection.close()
        return jsonify({
            "message": "Successfully connected to MySQL!",
            "database_version": result["version"]
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)